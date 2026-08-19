#!/usr/bin/env python3
"""
Registra Líneas Base de Configuración para un proyecto -- el artefacto que exige la subcláusula
8.1.3 de IEC 62304: "un conjunto de ELEMENTOS DE CONFIGURACIÓN y sus VERSIONES que comprenden la
configuración del SISTEMA SOFTWARE".

A diferencia del Listado de Ítems de Configuración (8.1.1), que es un catálogo acumulativo, una
Línea Base es un SNAPSHOT CONGELADO: un subconjunto de ítems ya registrados en 8.1.1, con sus
versiones exactas, más metadatos de cuándo y por qué se congeló (ver
reference/linea_base_por_ciclo_de_vida.md).

Esta skill NO da de alta ítems nuevos -- cada ítem de una línea base tiene que existir ya en el
sobre de evidencia que generó iec62304-8-1-1-listado-items-configuracion para el mismo proyecto
(pasado con --listado-ic). Si un ítem no está ahí, este script falla y dice cuál falta -- no lo
inventa ni lo agrega por su cuenta.

Este script NO genera el .xlsx final ni escribe trazabilidad -- eso lo hace la skill
iec62304-salida-trazabilidad.

Requiere que ya exista un contexto de proyecto (contexto_<slug>.json, generado por
contextualizacion-proyecto) con clasificación de riesgo resuelta y responsable de gestión de
configuración -- igual que 8.1.1 y 8.1.2.

Uso:
    python3 construir_evidencia_linea_base.py datos.json evidencia_linea_base.json --listado-ic evidencia_listado_ic_MiProyecto.json
    python3 construir_evidencia_linea_base.py datos.json evidencia_linea_base.json --listado-ic ... --existente lineas_base_previas.json

Formato de datos.json (UNA línea base por corrida):
{
  "proyecto": "Nombre del proyecto",
  "linea_base": {
    "id_lb": "LB-1",                          // identificador único de la línea base
    "fecha": "2026-08-14",                    // opcional
    "disparador": "Integración incremento 1", // opcional -- qué evento del ciclo de vida la originó
    "tag_commit": "v1.0-0-rc1",               // opcional -- referencia de VCS
    "aprobado_por": "Jose Perez",             // opcional -- quién firma el acta
    "referencia_acta": "Acta-LB1.pdf",        // opcional -- dónde vive el acta
    "ids_ic": ["IC001", "IC002", "IC004"]     // obligatorio -- IDs ya existentes en --listado-ic
  }
}

Con --existente, se le pasa un sobre ya generado antes para este proyecto: sus líneas base se
conservan, y la nueva se agrega -- rechaza si "id_lb" ya existe en el sobre previo (una línea
base no se reabre ni se sobrescribe).

Formato del sobre de salida -- mismo contrato genérico que usan las otras skills de cláusula, con
DOS grupos (una hoja de "Líneas Base" con los metadatos, y otra de "Ítems por Línea Base" con el
detalle de cada ítem congelado):
{
  "artefacto": "linea_base_configuracion",
  "clausula": "8.1.3",
  "proyecto": "...",
  "contexto_ref": "contexto_<slug>.json",
  "listado_ic_ref": "evidencia_listado_ic_<Proyecto>.json",
  "clasificacion_riesgo": "...",
  "responsable": "...",
  "clave_duplicado": ["ID LB"],
  "grupos": [
    {"nombre": "Líneas Base", "columnas": [...], "filas": [[...], ...]},
    {"nombre": "Ítems por Línea Base", "columnas": [...], "filas": [[...], ...]}
  ],
  "generado_en": "YYYY-MM-DD HH:MM"
}
"""

import sys
import json
import argparse
import re
import unicodedata
from pathlib import Path
from datetime import datetime

CAMPOS_LB = [
    ("id_lb", "ID LB"),
    ("fecha", "Fecha"),
    ("disparador", "Disparador / Gate"),
    ("tag_commit", "Tag o Commit (VCS)"),
    ("aprobado_por", "Aprobado por"),
    ("referencia_acta", "Referencia de Acta"),
]

CAMPOS_ITEM = [
    "ID LB", "ID IC", "Nombre del IC", "Tipo", "Proceso", "Versión", "Ubicación",
]

CLAVE_DUPLICADO = ["ID LB"]

PLACEHOLDER = "[Por completar]"


def slug(nombre):
    # Misma regla que contextualizacion-proyecto, iec62304-8-1-1-listado-items-configuracion,
    # iec62304-8-1-2-inventario-soup e iec62304-salida-trazabilidad -- tiene que seguir siendo
    # BYTE A BYTE idéntica en las cinco skills para que los archivos se encuentren entre sí por
    # convención de nombre.
    descompuesto = unicodedata.normalize("NFKD", nombre.strip().lower())
    sin_acentos = "".join(c for c in descompuesto if not unicodedata.combining(c))
    s = re.sub(r"[^a-zA-Z0-9]+", "-", sin_acentos).strip("-")
    return s or "proyecto"


def cargar_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def cargar_contexto(proyecto, ruta_explicita):
    ruta = Path(ruta_explicita) if ruta_explicita else Path(f"contexto_{slug(proyecto)}.json")
    if not ruta.exists():
        raise FileNotFoundError(
            f"No encuentro \"{ruta}\". Este script no genera contexto por su cuenta -- "
            f"corré primero la skill contextualizacion-proyecto para este proyecto "
            f"(scripts/gestionar_contexto.py) y después volvé a correr esto."
        )
    estado = cargar_json(ruta)
    if estado.get("proyecto", "").strip().lower() != proyecto.strip().lower():
        raise ValueError(
            f"\"{ruta}\" es el contexto de \"{estado.get('proyecto')}\", no de \"{proyecto}\". "
            f"Pasá --contexto con la ruta correcta."
        )
    actual = estado.get("actual", {})
    clasificacion = actual.get("clasificacion_riesgo")
    responsable_cm = (actual.get("responsables") or {}).get("gestion_configuracion")
    if not clasificacion or clasificacion == "Aún no definida":
        raise ValueError(
            f"\"{ruta}\" tiene clasificación de riesgo \"{clasificacion or '(sin definir)'}\" -- "
            f"generar evidencia de 8.1.3 requiere una clasificación resuelta (Clase A/B/C). "
            f"Completala con la skill de Contextualización antes de continuar."
        )
    if not responsable_cm:
        raise ValueError(
            f"\"{ruta}\" existe pero le falta el responsable de gestión de configuración -- "
            f"completalo con la skill de Contextualización antes de generar evidencia."
        )
    return ruta, actual


def cargar_catalogo_ic(ruta_listado_ic):
    """Lee el sobre de evidencia de 8.1.1 y arma un índice ID IC -> fila, para poder copiar
    Nombre/Tipo/Proceso/Versión/Ubicación de cada ítem que una línea base quiera congelar."""
    ruta = Path(ruta_listado_ic)
    if not ruta.exists():
        raise FileNotFoundError(
            f"No encuentro el listado de Ítems de Configuración \"{ruta}\". Una Línea Base no "
            f"puede construirse sin él -- corré primero iec62304-8-1-1-listado-items-configuracion "
            f"para este proyecto, o pasá --listado-ic con la ruta correcta."
        )
    sobre = cargar_json(ruta)
    if sobre.get("artefacto") != "listado_items_configuracion" or sobre.get("clausula") != "8.1.1":
        raise ValueError(
            f"\"{ruta}\" no tiene la forma de un sobre de 8.1.1 (artefacto=\"listado_items_configuracion\", "
            f"clausula=\"8.1.1\"). Revisá que sea el archivo correcto."
        )
    grupos = sobre.get("grupos", [])
    if not grupos:
        raise ValueError(f"\"{ruta}\" no tiene ítems de configuración registrados todavía.")
    columnas = grupos[0]["columnas"]
    indice_col = {nombre: i for i, nombre in enumerate(columnas)}
    for requerida in ("ID IC", "Nombre del IC", "Tipo", "Proceso", "Versión", "Ubicación"):
        if requerida not in indice_col:
            raise ValueError(f"\"{ruta}\" no tiene la columna \"{requerida}\" esperada -- ¿es un sobre de 8.1.1 vigente?")

    catalogo = {}
    for fila in grupos[0]["filas"]:
        id_ic = fila[indice_col["ID IC"]]
        catalogo[id_ic] = {
            "nombre_ic": fila[indice_col["Nombre del IC"]],
            "tipo": fila[indice_col["Tipo"]],
            "proceso": fila[indice_col["Proceso"]],
            "version": fila[indice_col["Versión"]],
            "ubicacion": fila[indice_col["Ubicación"]],
        }
    return ruta, catalogo


def cargar_existente(ruta_existente):
    """Lee un sobre de líneas base ya generado antes para este proyecto -- devuelve las filas de
    ambos grupos (para preservarlas) y el conjunto de ID LB ya usados (para rechazar duplicados)."""
    if not ruta_existente:
        return [], [], set()
    sobre_previo = cargar_json(ruta_existente)
    grupos = sobre_previo.get("grupos", [])
    filas_lb = grupos[0]["filas"] if len(grupos) > 0 else []
    filas_items = grupos[1]["filas"] if len(grupos) > 1 else []
    ids_lb_usados = {fila[0] for fila in filas_lb}
    return filas_lb, filas_items, ids_lb_usados


def completar(valor):
    if valor is None:
        return PLACEHOLDER
    valor = str(valor).strip()
    return valor if valor else PLACEHOLDER


def validar_linea_base(lb, ids_lb_usados, catalogo, ruta_catalogo):
    id_lb = (lb.get("id_lb") or "").strip()
    ids_ic = lb.get("ids_ic") or []

    errores = []
    if not id_lb:
        errores.append("falta \"id_lb\"")
    elif id_lb in ids_lb_usados:
        errores.append(
            f"\"id_lb\" \"{id_lb}\" ya existe -- una línea base no se reabre ni se sobrescribe, "
            f"usá un identificador nuevo"
        )
    if not ids_ic:
        errores.append("\"ids_ic\" está vacío -- una línea base sin ítems no es evidencia de nada")
    else:
        faltantes = [i for i in ids_ic if i not in catalogo]
        if faltantes:
            errores.append(
                f"estos ID IC no existen en \"{ruta_catalogo}\": {', '.join(faltantes)} -- "
                f"si corresponde, dalos de alta primero con iec62304-8-1-1-listado-items-configuracion"
            )

    if errores:
        raise ValueError(f"Línea base inválida -- " + "; ".join(errores))

    return id_lb, ids_ic


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("datos_json", help="Ruta al JSON con proyecto y la línea base a registrar")
    ap.add_argument("salida_json", help="Ruta del sobre de evidencia a generar (para la skill de Salida)")
    ap.add_argument("--listado-ic", required=True, help="Ruta al sobre de evidencia de 8.1.1 (evidencia_listado_ic_<Proyecto>.json)")
    ap.add_argument("--contexto", help="Ruta a contexto_<slug>.json (por defecto se busca junto al nombre del proyecto en el cwd)")
    ap.add_argument("--existente", help="Sobre de líneas base ya generado antes para este proyecto, para acumular en vez de reemplazar")
    args = ap.parse_args()

    datos = cargar_json(args.datos_json)
    proyecto = datos.get("proyecto", "").strip()
    if not proyecto:
        raise ValueError("Falta \"proyecto\" en datos.json.")
    lb = datos.get("linea_base")
    if not lb:
        raise ValueError("Falta \"linea_base\" en datos.json.")

    ruta_contexto, contexto = cargar_contexto(proyecto, args.contexto)
    ruta_catalogo, catalogo = cargar_catalogo_ic(args.listado_ic)
    filas_lb, filas_items, ids_lb_usados = cargar_existente(args.existente)

    id_lb, ids_ic = validar_linea_base(lb, ids_lb_usados, catalogo, ruta_catalogo)

    fila_lb = [
        id_lb,
        completar(lb.get("fecha")),
        completar(lb.get("disparador")),
        completar(lb.get("tag_commit")),
        completar(lb.get("aprobado_por")),
        completar(lb.get("referencia_acta")),
    ]
    filas_lb.append(fila_lb)

    for id_ic in ids_ic:
        item = catalogo[id_ic]
        filas_items.append([
            id_lb, id_ic, item["nombre_ic"], item["tipo"], item["proceso"], item["version"], item["ubicacion"],
        ])

    sobre = {
        "artefacto": "linea_base_configuracion",
        "clausula": "8.1.3",
        "proyecto": proyecto,
        "contexto_ref": str(ruta_contexto),
        "listado_ic_ref": str(ruta_catalogo),
        "clasificacion_riesgo": contexto["clasificacion_riesgo"],
        "responsable": contexto["responsables"]["gestion_configuracion"],
        "clave_duplicado": CLAVE_DUPLICADO,
        "grupos": [
            {"nombre": "Líneas Base", "columnas": [etq for _, etq in CAMPOS_LB], "filas": filas_lb},
            {"nombre": "Ítems por Línea Base", "columnas": CAMPOS_ITEM, "filas": filas_items},
        ],
        "generado_en": datetime.now().strftime("%Y-%m-%d %H:%M"),
    }

    Path(args.salida_json).parent.mkdir(parents=True, exist_ok=True)
    Path(args.salida_json).write_text(json.dumps(sobre, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"Evidencia lista: {args.salida_json}")
    print(f"Proyecto: {proyecto} -- {contexto['clasificacion_riesgo']} -- responsable de gestión de configuración: {contexto['responsables']['gestion_configuracion']}")
    print(f"Línea base registrada: {id_lb} ({len(ids_ic)} ítems congelados)")
    print(f"Líneas base en total: {len(filas_lb)}")
    print(
        "NOTA: esto todavía no es el .xlsx final -- falta que la skill iec62304-salida-trazabilidad "
        "tome este sobre y genere el artefacto (y actualice el mapa de cobertura del proyecto)."
    )


if __name__ == "__main__":
    main()
