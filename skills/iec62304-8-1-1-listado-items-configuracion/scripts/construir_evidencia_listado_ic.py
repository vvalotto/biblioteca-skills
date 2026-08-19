#!/usr/bin/env python3
"""
Releva los Ítems de Configuración (IC) de un proyecto y arma el "sobre" de evidencia
genérico que la skill compartida de Salida/Trazabilidad toma para generar el artefacto final
(.xlsx) y registrar la cobertura de la subcláusula 8.1.1 en el mapa de trazabilidad del
proyecto.

Este script NO genera el .xlsx final ni escribe trazabilidad -- eso lo hace la skill
iec62304-salida-trazabilidad. Lo que hace es la parte específica de 8.1.1: validar que cada
ítem sigue el esquema de identificación única que exige la cláusula (ver
reference/esquema_identificacion.md) y el estándar de versionado (ver
reference/estandar_versionado.md), y entregar el resultado en la forma tabular genérica que
cualquier adaptador de Salida sabe interpretar.

Requiere que ya exista un contexto de proyecto generado por la skill
contextualizacion-proyecto (archivo contexto_<slug-del-proyecto>.json en el directorio de
trabajo, o pasado explícitamente con --contexto). Si no existe, o si la clasificación de riesgo
sigue en "Aún no definida", este script no sigue -- falla y señala qué correr antes.

Uso:
    python3 construir_evidencia_listado_ic.py datos.json evidencia_listado_ic.json
    python3 construir_evidencia_listado_ic.py datos.json evidencia_listado_ic.json --contexto contexto_mi-proyecto.json
    python3 construir_evidencia_listado_ic.py datos.json evidencia_listado_ic.json --existente lista_previa.json

Formato de datos.json:
{
  "proyecto": "Nombre del proyecto",
  "items": [
    {
      "tipo": "DOC",                      // TIPO -- ver esquema_identificacion.md
      "proceso": "PLN",                   // PROCESO -- ver esquema_identificacion.md
      "nombre_base": "Plan_CM.docx",       // se arma "Nombre del IC" = TIPO_PROCESO_nombre_base
      "version": "v1.0-0",                // debe cumplir vX.Y-Z (estandar_versionado.md)
      "ubicacion": "...",
      "responsable": "...",
      "herramienta": "...",
      "fecha_aprobacion": "..."            // opcional, puede quedar en blanco
    },
    ...
  ]
}

Con --existente, se le pasa un sobre ya generado antes para este proyecto: los IDs de los
ítems que ya estaban se conservan, y los ítems nuevos de datos.json se numeran a continuación
(no se renumera todo desde cero cada vez que se agrega un ítem).

Formato del sobre de salida -- mismo contrato genérico que usa iec62304-8-1-2-inventario-soup:
{
  "artefacto": "listado_items_configuracion",
  "clausula": "8.1.1",
  "proyecto": "...",
  "contexto_ref": "contexto_<slug>.json",
  "clasificacion_riesgo": "...",
  "responsable": "...",
  "clave_duplicado": ["Nombre del IC"],
  "grupos": [
    {"nombre": "Ítems de Configuración", "columnas": [...], "filas": [[...], ...]}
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

TIPOS_VALIDOS = ["DOC", "SRC", "SPT", "BIN", "LIB", "CFG"]
PROCESOS_VALIDOS = ["PLN", "REQ", "DSN", "IMP", "VRF", "VAL", "RLS", "MNT"]
VERSION_RE = re.compile(r"^v\d+\.\d+-\d+$")

CAMPOS = [
    ("id_ic", "ID IC"),
    ("nombre_ic", "Nombre del IC"),
    ("tipo", "Tipo"),
    ("proceso", "Proceso"),
    ("version", "Versión"),
    ("ubicacion", "Ubicación"),
    ("responsable", "Responsable"),
    ("herramienta", "Herramienta"),
    ("fecha_aprobacion", "Fecha Aprobación / Firma"),
]

CLAVE_DUPLICADO = ["Nombre del IC"]

PLACEHOLDER = "[Por completar]"


def slug(nombre):
    # Misma regla que contextualizacion-proyecto, iec62304-8-1-2-inventario-soup e
    # iec62304-salida-trazabilidad -- tiene que seguir siendo BYTE A BYTE idéntica en las
    # cuatro skills para que los archivos se encuentren entre sí por convención de nombre.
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
            f"generar evidencia de 8.1.1 requiere una clasificación resuelta (Clase A/B/C). "
            f"Completala con la skill de Contextualización antes de continuar."
        )
    if not responsable_cm:
        raise ValueError(
            f"\"{ruta}\" existe pero le falta el responsable de gestión de configuración -- "
            f"completalo con la skill de Contextualización antes de generar evidencia."
        )
    return ruta, actual


def validar_item(item, idx):
    tipo = (item.get("tipo") or "").strip().upper()
    proceso = (item.get("proceso") or "").strip().upper()
    version = (item.get("version") or "").strip()
    nombre_base = (item.get("nombre_base") or "").strip()

    errores = []
    if tipo not in TIPOS_VALIDOS:
        errores.append(f"tipo \"{item.get('tipo')}\" no reconocido -- debe ser uno de: {', '.join(TIPOS_VALIDOS)}")
    if proceso not in PROCESOS_VALIDOS:
        errores.append(f"proceso \"{item.get('proceso')}\" no reconocido -- debe ser uno de: {', '.join(PROCESOS_VALIDOS)}")
    if not nombre_base:
        errores.append("falta \"nombre_base\"")
    if not version:
        errores.append("falta \"version\"")
    elif not VERSION_RE.match(version):
        errores.append(f"version \"{version}\" no sigue el patrón vX.Y-Z (ver reference/estandar_versionado.md)")

    if errores:
        raise ValueError(f"Ítem #{idx} inválido -- " + "; ".join(errores))

    return tipo, proceso, version, nombre_base


def completar(valor):
    if valor is None:
        return PLACEHOLDER
    valor = str(valor).strip()
    return valor if valor else PLACEHOLDER


def cargar_existente(ruta_existente):
    """Lee un sobre ya generado antes para este proyecto -- devuelve el máximo ID IC usado
    (para numerar los ítems nuevos a continuación) y las filas ya existentes (para preservarlas
    y detectar duplicados contra ellas, no solo contra los ítems de esta corrida)."""
    if not ruta_existente:
        return 0, []
    sobre_previo = cargar_json(ruta_existente)
    grupos = sobre_previo.get("grupos", [])
    filas_previas = grupos[0]["filas"] if grupos else []
    max_id = 0
    for fila in filas_previas:
        m = re.match(r"IC(\d+)$", fila[0])
        if m:
            max_id = max(max_id, int(m.group(1)))
    return max_id, filas_previas


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("datos_json", help="Ruta al JSON con proyecto e ítems relevados")
    ap.add_argument("salida_json", help="Ruta del sobre de evidencia a generar (para la skill de Salida)")
    ap.add_argument("--contexto", help="Ruta a contexto_<slug>.json (por defecto se busca junto al nombre del proyecto en el cwd)")
    ap.add_argument("--existente", help="Sobre ya generado antes para este proyecto, para continuar la numeración de ID IC")
    args = ap.parse_args()

    datos = cargar_json(args.datos_json)
    proyecto = datos.get("proyecto", "").strip()
    if not proyecto:
        raise ValueError("Falta \"proyecto\" en datos.json.")

    ruta_contexto, contexto = cargar_contexto(proyecto, args.contexto)

    max_id_previo, filas = cargar_existente(args.existente)
    vistos = {fila[1].lower() for fila in filas}  # columna 1: Nombre del IC

    items = datos.get("items", [])
    siguiente_id = max_id_previo + 1

    for i, item in enumerate(items, start=1):
        tipo, proceso, version, nombre_base = validar_item(item, i)
        nombre_ic = f"{tipo}_{proceso}_{nombre_base}"

        if nombre_ic.lower() in vistos:
            print(f"AVISO: posible duplicado -- \"{nombre_ic}\" ya aparece en la lista.", file=sys.stderr)
        vistos.add(nombre_ic.lower())

        fila = [
            f"IC{siguiente_id:03d}",
            nombre_ic,
            tipo,
            proceso,
            version,
            completar(item.get("ubicacion")),
            completar(item.get("responsable")),
            completar(item.get("herramienta")),
            completar(item.get("fecha_aprobacion")) if item.get("fecha_aprobacion") else "",
        ]
        filas.append(fila)
        siguiente_id += 1

    sobre = {
        "artefacto": "listado_items_configuracion",
        "clausula": "8.1.1",
        "proyecto": proyecto,
        "contexto_ref": str(ruta_contexto),
        "clasificacion_riesgo": contexto["clasificacion_riesgo"],
        "responsable": contexto["responsables"]["gestion_configuracion"],
        "clave_duplicado": CLAVE_DUPLICADO,
        "grupos": [
            {"nombre": "Ítems de Configuración", "columnas": [etq for _, etq in CAMPOS], "filas": filas}
        ],
        "generado_en": datetime.now().strftime("%Y-%m-%d %H:%M"),
    }

    Path(args.salida_json).parent.mkdir(parents=True, exist_ok=True)
    Path(args.salida_json).write_text(json.dumps(sobre, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"Evidencia lista: {args.salida_json}")
    print(f"Proyecto: {proyecto} -- {contexto['clasificacion_riesgo']} -- responsable de gestión de configuración: {contexto['responsables']['gestion_configuracion']}")
    print(f"Ítems de configuración: {len(filas)} en total ({len(items)} agregados en esta corrida)")
    print(
        "NOTA: esto todavía no es el .xlsx final -- falta que la skill iec62304-salida-trazabilidad "
        "tome este sobre y genere el artefacto (y actualice el mapa de cobertura del proyecto)."
    )


if __name__ == "__main__":
    main()
