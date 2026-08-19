# iec62304-salida-trazabilidad

Capa de Salida y Capa de Trazabilidad compartidas de la suite IEC 62304 (Capítulo 8, PID 6266).
Toma el sobre de evidencia genérico que produce cualquier skill de cláusula y genera el artefacto
normativo final en `.xlsx`, además de actualizar `Trazabilidad_[Proyecto].xlsx`, el mapa de
cobertura del proyecto precargado con las ocho subcláusulas del capítulo (8.1.1 a 8.1.3, 8.2.1 a
8.2.4, 8.3).

Es un patrón de puerto y adaptador: el contrato con cualquier skill de cláusula es la *forma* del
sobre (`artefacto`, `clausula`, `proyecto`, `contexto_ref`, `clasificacion_riesgo`,
`responsable`, `grupos`) — no una llamada de función. Ninguna skill de cláusula genera su propio
Excel ni escribe su propia fila de trazabilidad.

## Cuándo se activa

Después de que una skill de cláusula termina de relevar su evidencia y genera su sobre
(`evidencia_[artefacto]_[proyecto].json`), o cuando el usuario pide "generá el excel final",
"pasalo a Salida", "actualizá la trazabilidad", o "mapa de cobertura del capítulo 8".

## Entradas

- Un sobre de evidencia (`evidencia_*.json`) generado por cualquiera de las skills de cláusula:
  [`iec62304-8-1-1-listado-items-configuracion`](../iec62304-8-1-1-listado-items-configuracion/),
  [`iec62304-8-1-2-inventario-soup`](../iec62304-8-1-2-inventario-soup/),
  [`iec62304-8-1-3-linea-base-configuracion`](../iec62304-8-1-3-linea-base-configuracion/).

## Salidas

- `[Título]_[Proyecto].xlsx` — el artefacto normativo final (portada + una hoja por grupo del
  sobre).
- `Trazabilidad_[Proyecto].xlsx` — mapa de cobertura de las ocho subcláusulas del Capítulo 8,
  actualizado con la fila que corresponde al sobre procesado. Se crea precargado con las ocho
  filas desde la primera vez, para que la brecha de cobertura sea visible desde el inicio.

## Relación con otras skills

Es el punto de convergencia de toda la suite IEC 62304: cualquier skill de cláusula nueva que se
agregue debería entregar un sobre con esta misma forma en vez de repetir la lógica de generación
de Excel o trazabilidad.

## Archivos

- `scripts/generar_salida.py` — genera el artefacto y actualiza la trazabilidad. Uso:
  `python3 scripts/generar_salida.py evidencia_<artefacto>_<Proyecto>.json [--dir-salida ruta/]`.
- `reference/mapa_capitulo_8.md` — las ocho subcláusulas del Capítulo 8 con su texto normativo
  real, extraído textualmente de los documentos del PID 6266.
