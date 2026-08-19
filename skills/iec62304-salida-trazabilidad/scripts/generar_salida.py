#!/usr/bin/env python3
"""
Capa de Salida + Trazabilidad compartida (IEC 62304, Capítulo 8) -- toma el "sobre" de
evidencia genérico que produce cualquier skill de cláusula (inventario_soup, y las que se
migren después: listado de ítems de configuración, control de cambios, etc.) y hace dos cosas
que ninguna skill de cláusula tiene que saber hacer por su cuenta:

  1. Genera el artefacto normativo final (.xlsx) a partir del sobre -- una hoja por cada
     "grupo" del sobre, más una hoja de portada con los metadatos del proyecto.
  2. Actualiza el mapa de trazabilidad del proyecto (Trazabilidad_<Proyecto>.xlsx), precargado
     con las ocho subcláusulas del Capítulo 8 (ver reference/mapa_capitulo_8.md), completando
     la fila de la subcláusula que corresponde con la referencia al artefacto recién generado.

Puerto y adaptador -- por qué está separado así:
  `escribir_artefacto_xlsx()` y `actualizar_trazabilidad_xlsx()` son el ADAPTADOR concreto a
  archivo/Excel. La forma del sobre de entrada (ver el docstring de
  construir_evidencia_soup.py en la skill SOUP) es el PUERTO: cualquier otra skill de cláusula
  que entregue un sobre con esa misma forma puede usar este mismo script sin cambios. El día que
  haga falta un backend de base de datos, se agrega un adaptador nuevo (otro script, misma
  forma de entrada) -- no se toca ninguna skill de cláusula.

No inventa nada del contenido del sobre -- si el sobre no tiene un dato, lo deja vacío en el
artefacto o en la fila de trazabilidad. Este script tampoco valida reglas de negocio de la
cláusula (eso ya lo hizo la skill de cláusula al construir el sobre) -- solo transforma y
persiste.

Uso:
    python3 generar_salida.py evidencia_soup_MiProyecto.json
    python3 generar_salida.py evidencia_soup_MiProyecto.json --dir-salida ./salida

Con --dir-salida (por defecto, el directorio de trabajo actual) se escriben dos archivos:
  - <TituloArtefacto>_<Proyecto>.xlsx           -- el artefacto normativo final
  - Trazabilidad_<Proyecto>.xlsx                -- el mapa de cobertura del proyecto (se crea
                                                    precargado si no existía, o se actualiza si
                                                    ya existía)
"""

import sys
import json
import argparse
import re
import unicodedata
from pathlib import Path
from datetime import datetime

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

# ---------------------------------------------------------------------------
# Mapa precargado del Capítulo 8 -- ver reference/mapa_capitulo_8.md para la fuente
# (Cláusula - 8.1.docx, 8.2.docx, 8.3.docx). Cada tupla es
# (clausula_codigo, clausula_nombre, subclausula_nombre, descripcion).
# ---------------------------------------------------------------------------
MAPA_CAPITULO_8 = [
    ("8.1.1", "8.1 Identificación de la configuración",
     "Establecimiento de medios para identificar los ELEMENTOS DE CONFIGURACIÓN",
     "El FABRICANTE debe establecer un esquema para la identificación única de los ELEMENTOS "
     "DE CONFIGURACIÓN y sus VERSIONES para ser controlados de acuerdo a la planificación del "
     "desarrollo y configuración especificados en el apartado 5.1."),
    ("8.1.2", "8.1 Identificación de la configuración",
     "Identificación de SOUP",
     "Para cada ELEMENTO DE CONFIGURACIÓN del SOUP que se está usando, incluyendo las "
     "librerías normalizadas, el FABRICANTE debe documentar: a) el título; b) el FABRICANTE, "
     "y c) la designación única del SOUP."),
    ("8.1.3", "8.1 Identificación de la configuración",
     "Identificación de la documentación de configuración del SISTEMA",
     "El FABRICANTE debe documentar un conjunto de ELEMENTOS DE CONFIGURACIÓN y sus VERSIONES "
     "que comprenden la configuración del SISTEMA SOFTWARE."),
    ("8.2.1", "8.2 Control de cambios",
     "Aprobación de SOLICITUDES DE CAMBIO",
     "El FABRICANTE debe cambiar los ELEMENTOS DE CONFIGURACIÓN identificados para ser "
     "controlados de acuerdo al apartado 8.1 sólo en respuesta a una SOLICITUD DE CAMBIO "
     "aprobada."),
    ("8.2.2", "8.2 Control de cambios",
     "Implementación de los cambios",
     "El FABRICANTE debe implementar los cambios según se especifica en las SOLICITUDES DE "
     "CAMBIO. El FABRICANTE debe identificar y realizar cualquier ACTIVIDAD que necesite ser "
     "repetida como resultado del cambio, incluyendo los cambios de la clasificación de "
     "seguridad del software de los SISTEMAS SOFTWARE y ELEMENTOS SOFTWARE."),
    ("8.2.3", "8.2 Control de cambios",
     "Verificación de los cambios",
     "El FABRICANTE debe verificar las modificaciones, incluyendo la repetición de cualquier "
     "VERIFICACIÓN que haya sido invalidada por la modificación y teniendo en cuenta los "
     "apartados 5.7.3 y 9.7."),
    ("8.2.4", "8.2 Control de cambios",
     "Previsión de medios para la TRAZABILIDAD del cambio",
     "El FABRICANTE debe mantener registros de las relaciones y dependencias entre: a) "
     "SOLICITUD DE CAMBIO; b) INFORME DE PROBLEMA relevante; y c) aprobación de la SOLICITUD "
     "DE CAMBIO."),
    ("8.3", "8.3 Documentación relativa a la configuración",
     "Documentación relativa a la configuración (cláusula sin subcláusulas)",
     "El FABRICANTE debe mantener registros recuperables de la historia de los ELEMENTOS DE "
     "CONFIGURACIÓN controlados incluyendo la configuración del SISTEMA."),
]

CAPITULO_NOMBRE = "Capítulo 8 — Administración de la Configuración"

TRAZABILIDAD_COLUMNAS = [
    "Capítulo", "Cláusula", "Subcláusula (código)", "Subcláusula (nombre)", "Descripción",
    "Referencia a la evidencia", "Proyecto", "Fecha de cobertura",
]

# Título legible por "artefacto" -- extensible a medida que se migren más skills de cláusula.
# Si una skill nueva manda un "artefacto" que no está acá, se arma un título genérico a partir
# del identificador en vez de fallar -- no es motivo para bloquear la generación.
TITULOS_ARTEFACTO = {
    "inventario_soup": "Inventario SOUP",
    "listado_items_configuracion": "Listado de Ítems de Configuración",
    "linea_base_configuracion": "Línea Base de Configuración",
}

HEX_ENCABEZADO = "1E2761"


def slug(nombre):
    # Misma regla que contextualizacion-proyecto e iec62304-8-1-2-inventario-soup -- tiene que
    # seguir siendo BYTE A BYTE idéntica en las tres skills para que los archivos se encuentren
    # entre sí por convención de nombre.
    descompuesto = unicodedata.normalize("NFKD", nombre.strip().lower())
    sin_acentos = "".join(c for c in descompuesto if not unicodedata.combining(c))
    s = re.sub(r"[^a-zA-Z0-9]+", "-", sin_acentos).strip("-")
    return s or "proyecto"


def quitar_acentos(texto):
    # Los nombres de archivo no deben depender de tildes/eñes -- este mismo proyecto ya tuvo
    # fricción real con sincronización (placeholders de iCloud) cuando los nombres de archivo
    # traen caracteres no-ASCII. Se usa para nombre_archivo() y para el título de artefacto
    # cuando se arma el nombre del .xlsx (no para lo que se escribe DENTRO del archivo, que sí
    # conserva tildes para que se lea bien).
    descompuesto = unicodedata.normalize("NFKD", texto)
    return "".join(c for c in descompuesto if not unicodedata.combining(c))


def nombre_archivo(proyecto):
    # Para nombres de ARCHIVO (no de slug de búsqueda) se preserva más legibilidad que en
    # contexto_<slug>.json -- convención ya usada en los casos reales del PID
    # (Inventario_SOUP_Marcapasos.xlsx), reemplazando solo lo que Windows/Excel no aceptan.
    limpio = re.sub(r'[\\/:*?"<>|]', "", quitar_acentos(proyecto.strip()))
    return re.sub(r"\s+", "_", limpio)


def titulo_artefacto(identificador):
    if identificador in TITULOS_ARTEFACTO:
        return TITULOS_ARTEFACTO[identificador]
    return identificador.replace("_", " ").title()


CODIGOS_VALIDOS = {codigo for codigo, *_ in MAPA_CAPITULO_8}


def cargar_sobre(path):
    with open(path, encoding="utf-8") as f:
        sobre = json.load(f)
    faltantes = [c for c in ("artefacto", "clausula", "proyecto", "grupos") if c not in sobre]
    if faltantes:
        raise ValueError(
            f"El sobre \"{path}\" no tiene la forma esperada -- le falta: {', '.join(faltantes)}. "
            f"Este script espera el formato que produce una skill de cláusula (ver el docstring "
            f"de construir_evidencia_soup.py en la skill SOUP como referencia)."
        )
    if sobre["clausula"] not in CODIGOS_VALIDOS:
        raise ValueError(
            f"El sobre \"{path}\" trae clausula=\"{sobre['clausula']}\", que no está en el mapa "
            f"precargado del Capítulo 8 (ver reference/mapa_capitulo_8.md). Se valida esto antes "
            f"de escribir cualquier archivo, para no dejar un artefacto huérfano sin fila de "
            f"trazabilidad correspondiente. Códigos válidos: {', '.join(sorted(CODIGOS_VALIDOS))}."
        )
    return sobre


def _hoja_portada(wb, sobre):
    ws = wb.active
    ws.title = "Portada"
    filas = [
        ("Proyecto", sobre.get("proyecto", "")),
        ("Artefacto", titulo_artefacto(sobre.get("artefacto", ""))),
        ("Cláusula IEC 62304", sobre.get("clausula", "")),
        ("Clasificación de riesgo", sobre.get("clasificacion_riesgo", "")),
        ("Responsable (gestión de configuración)", sobre.get("responsable", "")),
        ("Contexto de origen", sobre.get("contexto_ref", "")),
        ("Generado en", sobre.get("generado_en", "")),
    ]
    ws.column_dimensions["A"].width = 36
    ws.column_dimensions["B"].width = 70
    for i, (campo, valor) in enumerate(filas, start=1):
        ws.cell(row=i, column=1, value=campo).font = Font(bold=True)
        ws.cell(row=i, column=2, value=valor)


def escribir_artefacto_xlsx(sobre, ruta):
    """ADAPTADOR a archivo Excel -- una hoja de portada + una hoja por grupo del sobre."""
    wb = Workbook()
    _hoja_portada(wb, sobre)

    for grupo in sobre.get("grupos", []):
        # Excel prohíbe / \ ? * [ ] : en nombres de hoja -- los grupos de SOUP los usan
        # ("SOUP de utilidad / herramienta"), así que se sanitizan antes de truncar a 31.
        crudo = grupo.get("nombre") or "Grupo"
        sanitizado = re.sub(r'[\\/\?\*\[\]:]', "-", crudo)
        nombre_hoja = sanitizado[:31]  # límite de Excel: 31 caracteres
        # Excel no permite hojas duplicadas -- si dos grupos truncan al mismo nombre, desambiguar.
        base, i = nombre_hoja, 2
        nombres_usados = {ws.title for ws in wb.worksheets}
        while nombre_hoja in nombres_usados:
            sufijo = f" ({i})"
            nombre_hoja = base[: 31 - len(sufijo)] + sufijo
            i += 1
        ws = wb.create_sheet(title=nombre_hoja)

        columnas = grupo.get("columnas", [])
        for col_idx, encabezado in enumerate(columnas, start=1):
            celda = ws.cell(row=1, column=col_idx, value=encabezado)
            celda.font = Font(bold=True, color="FFFFFF")
            celda.fill = PatternFill("solid", fgColor=HEX_ENCABEZADO)
            celda.alignment = Alignment(vertical="center", wrap_text=True)
            ws.column_dimensions[get_column_letter(col_idx)].width = 22

        for fila_idx, fila in enumerate(grupo.get("filas", []), start=2):
            for col_idx, valor in enumerate(fila, start=1):
                ws.cell(row=fila_idx, column=col_idx, value=valor)

        ws.freeze_panes = "A2"

    ruta.parent.mkdir(parents=True, exist_ok=True)
    wb.save(ruta)


def _crear_trazabilidad_precargada(proyecto):
    wb = Workbook()
    ws = wb.active
    ws.title = "Trazabilidad"

    for col_idx, encabezado in enumerate(TRAZABILIDAD_COLUMNAS, start=1):
        celda = ws.cell(row=1, column=col_idx, value=encabezado)
        celda.font = Font(bold=True, color="FFFFFF")
        celda.fill = PatternFill("solid", fgColor=HEX_ENCABEZADO)
        celda.alignment = Alignment(vertical="center", wrap_text=True)

    anchos = [30, 30, 18, 45, 60, 40, 25, 18]
    for col_idx, ancho in enumerate(anchos, start=1):
        ws.column_dimensions[get_column_letter(col_idx)].width = ancho

    for fila_idx, (codigo, clausula, subnombre, descripcion) in enumerate(MAPA_CAPITULO_8, start=2):
        ws.cell(row=fila_idx, column=1, value=CAPITULO_NOMBRE)
        ws.cell(row=fila_idx, column=2, value=clausula)
        ws.cell(row=fila_idx, column=3, value=codigo)
        ws.cell(row=fila_idx, column=4, value=subnombre)
        ws.cell(row=fila_idx, column=5, value=descripcion).alignment = Alignment(wrap_text=True)
        ws.cell(row=fila_idx, column=6, value="(sin evidencia todavía)")
        ws.cell(row=fila_idx, column=7, value=proyecto)
        ws.cell(row=fila_idx, column=8, value="")

    ws.freeze_panes = "A2"
    return wb


def actualizar_trazabilidad_xlsx(sobre, ruta, ruta_artefacto_relativa):
    """ADAPTADOR a archivo Excel -- crea el mapa precargado si no existe, y completa (o
    reemplaza) la fila de la subcláusula que corresponde al sobre con la referencia al
    artefacto recién generado."""
    proyecto = sobre["proyecto"]
    clausula = sobre["clausula"]
    ahora = datetime.now().strftime("%Y-%m-%d %H:%M")

    if ruta.exists():
        wb = load_workbook(ruta)
        ws = wb["Trazabilidad"] if "Trazabilidad" in wb.sheetnames else wb.active
        proyecto_existente = ws.cell(row=2, column=7).value
        if proyecto_existente and proyecto_existente.strip().lower() != proyecto.strip().lower():
            raise ValueError(
                f"\"{ruta}\" ya es la trazabilidad de \"{proyecto_existente}\", no de "
                f"\"{proyecto}\". Pasá --dir-salida distinto para no mezclar dos proyectos en "
                f"el mismo archivo -- el alcance de este mapa es siempre a nivel de proyecto."
            )
    else:
        wb = _crear_trazabilidad_precargada(proyecto)
        ws = wb["Trazabilidad"]

    fila_encontrada = None
    for row in ws.iter_rows(min_row=2, max_row=ws.max_row):
        if row[2].value == clausula:  # columna C: Subcláusula (código)
            fila_encontrada = row
            break

    if fila_encontrada is None:
        raise ValueError(
            f"La cláusula \"{clausula}\" que trae el sobre no está en el mapa precargado del "
            f"Capítulo 8 (ver reference/mapa_capitulo_8.md). Revisá que el campo \"clausula\" "
            f"del sobre tenga el código correcto (por ejemplo \"8.1.2\")."
        )

    fila_encontrada[5].value = ruta_artefacto_relativa  # columna F: Referencia a la evidencia
    fila_encontrada[7].value = ahora  # columna H: Fecha de cobertura

    ruta.parent.mkdir(parents=True, exist_ok=True)
    wb.save(ruta)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("sobre_json", help="Ruta al sobre de evidencia generado por una skill de cláusula")
    ap.add_argument("--dir-salida", default=".", help="Directorio donde escribir los .xlsx (por defecto, el actual)")
    args = ap.parse_args()

    sobre = cargar_sobre(args.sobre_json)
    dir_salida = Path(args.dir_salida)

    base_proyecto = nombre_archivo(sobre["proyecto"])
    titulo = quitar_acentos(titulo_artefacto(sobre["artefacto"])).replace(" ", "_")
    ruta_artefacto = dir_salida / f"{titulo}_{base_proyecto}.xlsx"
    ruta_trazabilidad = dir_salida / f"Trazabilidad_{base_proyecto}.xlsx"

    escribir_artefacto_xlsx(sobre, ruta_artefacto)
    print(f"Artefacto generado: {ruta_artefacto}")

    actualizar_trazabilidad_xlsx(sobre, ruta_trazabilidad, ruta_artefacto.name)
    print(f"Trazabilidad actualizada: {ruta_trazabilidad}  (fila {sobre['clausula']})")


if __name__ == "__main__":
    main()
