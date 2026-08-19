# contextualizacion-proyecto

Capa de Entrada compartida de la suite de skills IEC 62304 (línea PID 6266). Releva y persiste el
contexto de un proyecto de software médico — las seis secciones del formulario original del PID
6266 (información general, alcance de gestión de configuración, entorno técnico, equipo y roles,
procesos existentes, evidencias esperadas) — en un archivo `contexto_<slug-del-proyecto>.json`
reutilizable por cualquier otra skill de cláusula, para no volver a preguntar lo mismo en cada
una.

## Cuándo se activa

Al empezar a trabajar en el cumplimiento normativo de un proyecto nuevo, o cuando otra skill de
cláusula necesita contexto y no existe todavía un `contexto_*.json` en el directorio de trabajo.
También si cambió el tipo de software, la clasificación de riesgo, algún responsable, o
cualquier otro dato de un proyecto ya contextualizado.

## Entradas

Las seis secciones del formulario, relevadas sección por sección en conversación con el usuario.
Solo cuatro campos son obligatorios para crear un contexto: `proyecto`, `tipo_software`,
`clasificacion_riesgo` y `responsables.gestion_configuracion` — el resto se completa
progresivamente.

## Salidas

- `contexto_<slug-del-proyecto>.json` — el contrato compartido que leen todas las demás skills
  de cláusula. Los cambios en campos de gobernanza (`tipo_software`, `clasificacion_riesgo`,
  responsables) requieren `motivo_cambio` y quedan archivados en `historial`, sin pisar el valor
  anterior.

## Relación con otras skills

Es la Capa de Entrada de toda la suite IEC 62304 de este repo. Todas las skills de cláusula
(`iec62304-8-1-1-listado-items-configuracion`, `iec62304-8-1-2-inventario-soup`,
`iec62304-8-1-3-linea-base-configuracion`, `gestion-cambios-iec62304-8-2`) leen el archivo que
produce esta skill en vez de pedir el contexto por su cuenta. Ver [CLAUDE.md](../../CLAUDE.md)
para el mapa completo de la cadena de dependencias.

## Archivos

- `scripts/gestionar_contexto.py` — crea, actualiza y consulta `contexto_<slug>.json`. Uso:
  `python3 scripts/gestionar_contexto.py datos.json` (crear/actualizar) o
  `python3 scripts/gestionar_contexto.py --leer contexto_<slug>.json` (solo consultar).
- `reference/clasificacion_riesgo_iec62304.md` — definiciones de Clase A/B/C/Aún no definida.
- `reference/formulario_original.md` — las seis secciones del formulario original del PID, con
  el caso real FES_PIE_EQUINO como referencia de completitud.
