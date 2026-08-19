#!/usr/bin/env python3
"""
Releva los componentes SOUP de un proyecto y arma el "sobre" de evidencia genérico
que la skill compartida de Salida/Trazabilidad va a tomar para generar el artefacto
final (.xlsx, y eventualmente otros backends) y registrar la cobertura de la
subcláusula 8.1.2 en el mapa de trazabilidad del proyecto.

Este script YA NO genera el .xlsx final ni escribe ninguna hoja de trazabilidad --
esas dos responsabilidades se movieron a la skill compartida de Salida
(pendiente de construir). Lo que hace este script es exactamente la parte que sigue
siendo específica de SOUP: clasificar componentes, aplicar el glosario y las reglas
de completitud, y entregar el resultado en la forma tabular genérica que cualquier
adaptador de Salida sabe interpretar sin conocer nada de IEC 62304.

Requiere que ya exista un contexto de proyecto generado por la skill
`contextualizacion-proyecto` (archivo contexto_<slug-del-proyecto>.json en el
directorio de trabajo, o pasado explícitamente con --contexto). Si no existe, este
script no adivina ni pide los datos por su cuenta -- falla y señala qué correr antes.
Tampoco sigue si la clasificación de riesgo del contexto sigue en "Aún no definida" --
ese valor sirve para arrancar la contextualización del proyecto, no para generar
evidencia de cumplimiento (ver reference/clasificacion_riesgo_iec62304.md de esa skill).

Uso:
    python3 construir_evidencia_soup.py datos.json evidencia_soup.json
    python3 construir_evidencia_soup.py datos.json evidencia_soup.json --contexto contexto_mi-proyecto.json

Formato de datos.json (ya no lleva "contexto" -- eso ahora vive aparte, en el archivo
que produce la skill de Contextualización):
{
  "proyecto": "Nombre del proyecto",
  "componentes": [
    {
      "categoria": "SOUP de base / plataforma",
      "componente": "...", "origen": "...", "fabricante": "...", "version": "...",
      "proposito": "...", "riesgos": "...", "documento_fuente": "...",
      "uso": "...", "fecha_inclusion": "...", "referencia_origen": "..."
    },
    ...
  ]
}

Formato del sobre de salida (evidencia_soup.json) -- este es el contrato con la
skill de Salida, no específico de ningún backend:
{
  "artefacto": "inventario_soup",
  "clausula": "8.1.2",
  "proyecto": "...",
  "contexto_ref": "contexto_<slug>.json",
  "clasificacion_riesgo": "...",     // copiado del contexto, para lectura rápida
  "responsable": "...",              // copiado de actual.responsables.gestion_configuracion
  "clave_duplicado": ["Componente", "Versión"],
  "grupos": [
    {"nombre": "SOUP de base / plataforma", "columnas": [...], "filas": [[...], ...]},
    ...  // una entrada por cada una de las 6 categorías, incluso si tiene 0 filas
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

CATEGORIAS = [
    "SOUP de base / plataforma",
    "SOUP de utilidad / herramienta",
    "Bibliotecas de terceros (públicas)",
    "Bibliotecas de terceros (propietarias)",
    "Componentes internos reutilizados",
    "Plugins / Drivers / Firmware externo",
]

CAMPOS = [
    ("componente", "Componente"),
    ("origen", "Origen"),
    ("fabricante", "Fabricante"),
    ("version", "Versión"),
    ("proposito", "Propósito"),
    ("riesgos", "Riesgos conocidos"),
    ("documento_fuente", "Documento fuente"),
    ("uso", "Uso en módulo/sistema"),
    ("fecha_inclusion", "Fecha de inclusión"),
    ("referencia_origen", "Referencia de Origen"),
]

CLAVE_DUPLICADO = ["Componente", "Versión"]

PLACEHOLDER = "[Por completar]"


def slug(nombre):
    """Misma regla que usa contextualizacion-proyecto -- para poder
    encontrar contexto_<slug>.json de un proyecto sin que el usuario tenga que
    pasar la ruta a mano si ya siguió la convención por defecto. Tiene que ser
    BYTE A BYTE la misma regla en ambas skills -- si una la cambia y la otra no,
    dejan de poder encontrarse los archivos entre sí."""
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
            f"generar evidencia SOUP requiere una clasificación resuelta (Clase A/B/C). Completala "
            f"con la skill de Contextualización antes de continuar."
        )
    if not responsable_cm:
        raise ValueError(
            f"\"{ruta}\" existe pero le falta el responsable de gestión de configuración -- "
            f"completalo con la skill de Contextualización antes de generar evidencia."
        )
    return ruta, actual


def validar_categoria(cat, idx_componente):
    if cat not in CATEGORIAS:
        raise ValueError(
            f"Componente #{idx_componente}: categoría \"{cat}\" no reconocida. "
            f"Debe ser una de:\n  - " + "\n  - ".join(CATEGORIAS)
        )


def completar(valor):
    if valor is None:
        return PLACEHOLDER
    valor = str(valor).strip()
    return valor if valor else PLACEHOLDER


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("datos_json", help="Ruta al JSON con proyecto y componentes relevados (sin bloque contexto)")
    ap.add_argument("salida_json", help="Ruta del sobre de evidencia a generar (para la skill de Salida)")
    ap.add_argument("--contexto", help="Ruta a contexto_<slug>.json (por defecto se busca junto al nombre del proyecto en el cwd)")
    args = ap.parse_args()

    datos = cargar_json(args.datos_json)
    proyecto = datos.get("proyecto", "").strip()
    if not proyecto:
        raise ValueError("Falta \"proyecto\" en datos.json.")

    ruta_contexto, contexto = cargar_contexto(proyecto, args.contexto)

    componentes = datos.get("componentes", [])
    grupos = {cat: {"nombre": cat, "columnas": [etq for _, etq in CAMPOS], "filas": []} for cat in CATEGORIAS}
    conteo = {cat: 0 for cat in CATEGORIAS}
    vistos = set()

    for i, comp in enumerate(componentes, start=1):
        cat = comp.get("categoria", "").strip()
        validar_categoria(cat, i)

        fila = [completar(comp.get(clave)) for clave, _ in CAMPOS]

        clave_dup = (cat, fila[0].lower(), fila[3].lower())
        if clave_dup in vistos:
            print(
                f"AVISO: posible duplicado -- \"{fila[0]}\" versión \"{fila[3]}\" ya aparece en \"{cat}\".",
                file=sys.stderr,
            )
        vistos.add(clave_dup)

        grupos[cat]["filas"].append(fila)
        conteo[cat] += 1

    sobre = {
        "artefacto": "inventario_soup",
        "clausula": "8.1.2",
        "proyecto": proyecto,
        "contexto_ref": str(ruta_contexto),
        "clasificacion_riesgo": contexto["clasificacion_riesgo"],
        "responsable": contexto["responsables"]["gestion_configuracion"],
        "clave_duplicado": CLAVE_DUPLICADO,
        "grupos": [grupos[cat] for cat in CATEGORIAS],
        "generado_en": datetime.now().strftime("%Y-%m-%d %H:%M"),
    }

    Path(args.salida_json).parent.mkdir(parents=True, exist_ok=True)
    Path(args.salida_json).write_text(json.dumps(sobre, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"Evidencia lista: {args.salida_json}")
    print(
        f"Proyecto: {proyecto} -- {contexto['clasificacion_riesgo']} -- "
        f"responsable de gestión de configuración: {contexto['responsables']['gestion_configuracion']}"
    )
    print("Componentes por categoría:")
    for cat in CATEGORIAS:
        marca = "" if conteo[cat] > 0 else "  <- sin componentes relevados (queda solo encabezado)"
        print(f"  - {cat}: {conteo[cat]}{marca}")
    print(
        "NOTA: esto todavía no es el .xlsx final -- falta que la skill de Salida/Trazabilidad "
        "tome este sobre y genere el artefacto (y actualice el mapa de cobertura del proyecto)."
    )


if __name__ == "__main__":
    main()
