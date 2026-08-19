#!/usr/bin/env python3
"""
Crea o actualiza el archivo de contexto de un proyecto -- el artefacto que produce la
Capa de Entrada compartida y que cualquier skill de cláusula (SOUP 8.1.2, futuro
Listado de IC 8.1.1, Control de Cambios 8.2, etc.) puede leer en vez de volver a
preguntar lo mismo.

Reproduce las 6 secciones del formulario de contextualización original del PID 6266
(`Formulario_Contextualización_Proyecto_CM.docx` -- ver reference/formulario_original.md),
no solo el subconjunto mínimo (clasificación de riesgo + responsable) de la primera
versión de esta skill.

El contrato entre skills es este archivo: contexto_<slug-del-proyecto>.json.
Cualquier otra skill que necesite el contexto de un proyecto simplemente lee ese
archivo (con Read, no hace falta pasar por este script) y usa el bloque "actual".

Uso:
    python3 gestionar_contexto.py datos.json                       # crea o actualiza
    python3 gestionar_contexto.py datos.json --destino ruta.json   # ruta explícita
    python3 gestionar_contexto.py --leer contexto_proyecto.json    # muestra el estado actual

Formato de datos.json (entrada) -- solo "proyecto", "tipo_software", "clasificacion_riesgo"
y "responsables.gestion_configuracion" son obligatorios para CREAR un contexto; el resto
se puede completar después, en cualquier actualización posterior:
{
  "proyecto": "Nombre del proyecto",

  "tipo_software": "Software embebido" | "Software como dispositivo médico autónomo (SaMD)" | "Software accesorio a hardware médico",
  "descripcion_producto": "... (opcional)",
  "clasificacion_riesgo": "Clase A" | "Clase B" | "Clase C" | "Aún no definida",

  "tiene_plan_cm_previo": true/false,               // opcional
  "usa_control_versiones": true/false,              // opcional
  "herramienta_control_versiones": "...",           // opcional
  "elementos_configurables": ["Código fuente", "Documentación técnica", ...],  // opcional

  "entorno_tecnico": {                              // todo opcional
    "ide_lenguajes_frameworks": "...",
    "repositorio_centralizado": true/false,
    "usa_ci": true/false,
    "herramientas_ci": "..."
  },

  "equipo": "... (cantidad o descripción de roles, opcional)",
  "responsables": {
    "gestion_configuracion": "...",    // obligatorio
    "control_versiones": "...",        // opcional
    "validacion_software": "..."       // opcional
  },

  "procedimiento_repositorios": true/false,         // opcional
  "procedimiento_empaquetado": true/false,          // opcional
  "frecuencia_versiones": "Bajo demanda" | "Semanal" | "Mensual" | "Otro: ...",  // opcional

  "evidencias_esperadas": ["Plantilla de Plan de Configuración", ...],  // opcional

  "motivo_cambio": "..."   // obligatorio SOLO si esta corrida cambia tipo_software,
                            // clasificacion_riesgo, o cualquiera de los 3 responsables
                            // de un contexto que ya existía
}

Los campos fuera de "tipo_software", "clasificacion_riesgo" y "responsables.*" se
actualizan libremente, sin exigir motivo -- son información descriptiva que se va
completando de a poco, no decisiones de gobernanza.
"""

import sys
import json
import argparse
import re
import unicodedata
from pathlib import Path
from datetime import datetime

CLASIFICACIONES_VALIDAS = ("Clase A", "Clase B", "Clase C", "Aún no definida")
TIPOS_SOFTWARE_VALIDOS = (
    "Software embebido",
    "Software como dispositivo médico autónomo (SaMD)",
    "Software accesorio a hardware médico",
)
ROLES_RESPONSABLES = ("gestion_configuracion", "control_versiones", "validacion_software")

# Campos que, si cambian sobre un contexto ya existente, exigen motivo_cambio y quedan
# archivados en el historial -- son decisiones de gobernanza, no datos descriptivos.
CAMPOS_VERSIONABLES = ("tipo_software", "clasificacion_riesgo") + tuple(
    f"responsables.{r}" for r in ROLES_RESPONSABLES
)


def slug(nombre):
    # Normalizar tildes/eñes ANTES de filtrar no-alfanuméricos -- si no, "Infusión"
    # pierde la "ó" en vez de convertirse en "o" (bug real encontrado probando esta
    # skill con nombres de proyecto en español).
    descompuesto = unicodedata.normalize("NFKD", nombre.strip().lower())
    sin_acentos = "".join(c for c in descompuesto if not unicodedata.combining(c))
    s = re.sub(r"[^a-zA-Z0-9]+", "-", sin_acentos).strip("-")
    return s or "proyecto"


def cargar_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def armar_actual(datos, base=None):
    """Arma el bloque 'actual' completo a partir de datos.json, heredando de 'base'
    (el contexto previo, si existe) cualquier campo que esta corrida no toque."""
    base = base or {}
    base_resp = base.get("responsables", {})
    if not isinstance(base_resp, dict):
        base_resp = {}
    datos_resp = datos.get("responsables", {})
    base_entorno = base.get("entorno_tecnico", {})
    if not isinstance(base_entorno, dict):
        # Contexto generado con una versión anterior de esta skill, donde
        # entorno_tecnico era texto libre en vez de un objeto estructurado.
        # No hay forma de migrar ese texto a los 4 subcampos nuevos sin
        # inventar una interpretación -- se descarta y se vuelve a pedir,
        # en vez de romper o adivinar cómo repartirlo.
        base_entorno = {}
    datos_entorno = datos.get("entorno_tecnico", {})

    def valor(clave, default=None):
        return datos[clave] if clave in datos else base.get(clave, default)

    return {
        # 1. Información general
        "tipo_software": valor("tipo_software"),
        "descripcion_producto": valor("descripcion_producto"),
        "clasificacion_riesgo": valor("clasificacion_riesgo"),
        # 2. Alcance del sistema de gestión de configuración
        "tiene_plan_cm_previo": valor("tiene_plan_cm_previo"),
        "usa_control_versiones": valor("usa_control_versiones"),
        "herramienta_control_versiones": valor("herramienta_control_versiones"),
        "elementos_configurables": valor("elementos_configurables", []),
        # 3. Entorno técnico
        "entorno_tecnico": {
            "ide_lenguajes_frameworks": datos_entorno.get(
                "ide_lenguajes_frameworks", base_entorno.get("ide_lenguajes_frameworks")
            ),
            "repositorio_centralizado": datos_entorno.get(
                "repositorio_centralizado", base_entorno.get("repositorio_centralizado")
            ),
            "usa_ci": datos_entorno.get("usa_ci", base_entorno.get("usa_ci")),
            "herramientas_ci": datos_entorno.get("herramientas_ci", base_entorno.get("herramientas_ci")),
        },
        # 4. Equipo y roles
        "equipo": valor("equipo"),
        "responsables": {
            "gestion_configuracion": datos_resp.get(
                "gestion_configuracion", base_resp.get("gestion_configuracion")
            ),
            "control_versiones": datos_resp.get("control_versiones", base_resp.get("control_versiones")),
            "validacion_software": datos_resp.get(
                "validacion_software", base_resp.get("validacion_software")
            ),
        },
        # 5. Procesos y procedimientos existentes
        "procedimiento_repositorios": valor("procedimiento_repositorios"),
        "procedimiento_empaquetado": valor("procedimiento_empaquetado"),
        "frecuencia_versiones": valor("frecuencia_versiones"),
        # 6. Requisitos normativos y evidencias
        "evidencias_esperadas": valor("evidencias_esperadas", []),
    }


def validar_obligatorios(actual, es_actualizacion):
    if not es_actualizacion:
        faltantes = []
        if not actual.get("tipo_software"):
            faltantes.append("tipo_software")
        elif actual["tipo_software"] not in TIPOS_SOFTWARE_VALIDOS:
            raise ValueError(
                f"tipo_software=\"{actual['tipo_software']}\" no es válido. Debe ser uno de:\n  - "
                + "\n  - ".join(TIPOS_SOFTWARE_VALIDOS)
            )
        if not actual.get("clasificacion_riesgo"):
            faltantes.append("clasificacion_riesgo")
        if not actual.get("responsables", {}).get("gestion_configuracion"):
            faltantes.append("responsables.gestion_configuracion")
        if faltantes:
            raise ValueError(
                "Faltan campos obligatorios para crear un contexto nuevo: " + ", ".join(faltantes) + ". "
                "Ver el docstring de este script -- son los únicos 4 datos que esta skill no permite "
                "dejar sin resolver desde el arranque."
            )

    clasificacion = actual.get("clasificacion_riesgo")
    if clasificacion and clasificacion not in CLASIFICACIONES_VALIDAS:
        raise ValueError(
            f"clasificacion_riesgo=\"{clasificacion}\" no es válida. Debe ser una de: "
            f"{', '.join(CLASIFICACIONES_VALIDAS)} (ver reference/clasificacion_riesgo_iec62304.md)."
        )
    tipo = actual.get("tipo_software")
    if tipo and tipo not in TIPOS_SOFTWARE_VALIDOS:
        raise ValueError(
            f"tipo_software=\"{tipo}\" no es válido. Debe ser uno de:\n  - " + "\n  - ".join(TIPOS_SOFTWARE_VALIDOS)
        )


def obtener(d, ruta):
    """Lee d['a']['b'] a partir de una ruta 'a.b'."""
    partes = ruta.split(".")
    v = d
    for p in partes:
        v = (v or {}).get(p)
    return v


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("datos_json", nargs="?", help="Ruta al JSON con el contexto a crear/actualizar")
    ap.add_argument("--destino", help="Ruta del contexto_<slug>.json (por defecto, se arma del nombre del proyecto en el cwd actual)")
    ap.add_argument("--leer", metavar="RUTA", help="Solo mostrar el estado actual de un contexto ya generado, sin modificarlo")
    args = ap.parse_args()

    if args.leer:
        print(json.dumps(cargar_json(args.leer), ensure_ascii=False, indent=2))
        return

    if not args.datos_json:
        ap.error("falta datos_json (o usá --leer para consultar un contexto existente)")

    datos = cargar_json(args.datos_json)
    proyecto = datos.get("proyecto", "").strip()
    if not proyecto:
        raise ValueError("Falta \"proyecto\" -- toda la Capa de Entrada gira sobre a qué proyecto pertenece este contexto.")

    destino = Path(args.destino) if args.destino else Path(f"contexto_{slug(proyecto)}.json")
    existe = destino.exists()
    ahora = datetime.now().strftime("%Y-%m-%d %H:%M")

    if not existe:
        actual = armar_actual(datos)
        validar_obligatorios(actual, es_actualizacion=False)
        estado = {
            "proyecto": proyecto,
            "version": 1,
            "fecha_creacion": ahora,
            "fecha_actualizacion": ahora,
            "actual": actual,
            "historial": [],
        }
        destino.write_text(json.dumps(estado, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"Contexto creado: {destino}  (versión 1)")
        print(
            f"Proyecto: {proyecto} -- {actual['tipo_software']} -- {actual['clasificacion_riesgo']} -- "
            f"responsable de gestión de configuración: {actual['responsables']['gestion_configuracion']}"
        )
        return

    # Actualización de un contexto existente
    estado = cargar_json(destino)
    if estado.get("proyecto", "").strip().lower() != proyecto.lower():
        raise ValueError(
            f"El archivo {destino} ya existe para el proyecto \"{estado.get('proyecto')}\", "
            f"no para \"{proyecto}\". Usá --destino para apuntar a un archivo distinto."
        )

    anterior = estado["actual"]
    nuevo = armar_actual(datos, base=anterior)
    validar_obligatorios(nuevo, es_actualizacion=True)

    cambios = {c: (obtener(anterior, c), obtener(nuevo, c)) for c in CAMPOS_VERSIONABLES if obtener(anterior, c) != obtener(nuevo, c)}
    resto_cambio = anterior != nuevo

    if not resto_cambio:
        print(f"Sin cambios respecto de la versión {estado['version']} -- no se modifica {destino}.")
        return

    if cambios:
        motivo = datos.get("motivo_cambio", "").strip()
        if not motivo:
            raise ValueError(
                "Esta actualización cambia " + ", ".join(cambios.keys()) + " -- eso exige \"motivo_cambio\". "
                "Un cambio de tipo de software, clasificación de riesgo, o de responsables a mitad de "
                "proyecto tiene que quedar justificado en el historial, no solo registrado."
            )
        estado["historial"].append({
            "version": estado["version"],
            "vigente_hasta": ahora,
            **anterior,
            "motivo_del_cambio_siguiente": motivo,
        })
        estado["version"] += 1

    estado["fecha_actualizacion"] = ahora
    estado["actual"] = nuevo
    destino.write_text(json.dumps(estado, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"Contexto actualizado: {destino}  (versión {estado['version']})")
    for campo, (viejo, val_nuevo) in cambios.items():
        print(f"  - {campo}: \"{viejo}\" -> \"{val_nuevo}\"")
    if cambios:
        print(f"  Motivo: {datos.get('motivo_cambio', '').strip()}")
        print(
            f"AVISO: los artefactos de evidencia generados con la versión anterior del contexto "
            f"quedaron con datos que ya no son los vigentes. Revisá si corresponde regenerarlos."
        )
    else:
        print("  (se completaron/ajustaron campos descriptivos -- no requirió motivo)")


if __name__ == "__main__":
    main()
