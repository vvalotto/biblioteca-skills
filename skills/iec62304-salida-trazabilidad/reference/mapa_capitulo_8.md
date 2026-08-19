# Mapa de cobertura — Capítulo 8, Administración de la Configuración (IEC 62304)

Fuente: `Cláusula - 8.1.docx`, `Cláusula - 8.2.docx`, `Cláusula - 8.3.docx` (PID 6266). Texto
reproducido tal cual la norma -- los términos en mayúscula (FABRICANTE, ELEMENTO DE
CONFIGURACIÓN, SOUP, SOLICITUD DE CAMBIO, VERIFICACIÓN, TRAZABILIDAD, INFORME DE PROBLEMA,
SISTEMA SOFTWARE) son términos definidos por la norma, no un error de tipeo. Las ocho
subcláusulas aplican por igual a Clase A, B y C -- no hay exención por clase de riesgo en este
capítulo.

Esta es la estructura **precargada** que usa `scripts/generar_salida.py` para crear
`Trazabilidad_<Proyecto>.xlsx`: las ocho filas existen desde el primer momento, con o sin
evidencia todavía generada, para que el mapa de cobertura sea visible como gap-analysis incluso
antes de que el proyecto tenga un solo artefacto.

## 8.1 — Identificación de la configuración

| Subcláusula | Nombre | Descripción |
|---|---|---|
| 8.1.1 | Establecimiento de medios para identificar los ELEMENTOS DE CONFIGURACIÓN | El FABRICANTE debe establecer un esquema para la identificación única de los ELEMENTOS DE CONFIGURACIÓN y sus VERSIONES para ser controlados de acuerdo a la planificación del desarrollo y configuración especificados en el apartado 5.1. |
| 8.1.2 | Identificación de SOUP | Para cada ELEMENTO DE CONFIGURACIÓN del SOUP que se está usando, incluyendo las librerías normalizadas, el FABRICANTE debe documentar: a) el título; b) el FABRICANTE, y c) la designación única del SOUP. |
| 8.1.3 | Identificación de la documentación de configuración del SISTEMA | El FABRICANTE debe documentar un conjunto de ELEMENTOS DE CONFIGURACIÓN y sus VERSIONES que comprenden la configuración del SISTEMA SOFTWARE. |

## 8.2 — Control de cambios

| Subcláusula | Nombre | Descripción |
|---|---|---|
| 8.2.1 | Aprobación de SOLICITUDES DE CAMBIO | El FABRICANTE debe cambiar los ELEMENTOS DE CONFIGURACIÓN identificados para ser controlados de acuerdo al apartado 8.1 sólo en respuesta a una SOLICITUD DE CAMBIO aprobada. |
| 8.2.2 | Implementación de los cambios | El FABRICANTE debe implementar los cambios según se especifica en las SOLICITUDES DE CAMBIO. El FABRICANTE debe identificar y realizar cualquier ACTIVIDAD que necesite ser repetida como resultado del cambio, incluyendo los cambios de la clasificación de seguridad del software de los SISTEMAS SOFTWARE y ELEMENTOS SOFTWARE. |
| 8.2.3 | Verificación de los cambios | El FABRICANTE debe verificar las modificaciones, incluyendo la repetición de cualquier VERIFICACIÓN que haya sido invalidada por la modificación y teniendo en cuenta los apartados 5.7.3 y 9.7. |
| 8.2.4 | Previsión de medios para la TRAZABILIDAD del cambio | El FABRICANTE debe mantener registros de las relaciones y dependencias entre: a) SOLICITUD DE CAMBIO; b) INFORME DE PROBLEMA relevante; y c) aprobación de la SOLICITUD DE CAMBIO. |

## 8.3 — Documentación relativa a la configuración (sin subcláusulas)

| Subcláusula | Nombre | Descripción |
|---|---|---|
| 8.3 | Documentación relativa a la configuración | El FABRICANTE debe mantener registros recuperables de la historia de los ELEMENTOS DE CONFIGURACIÓN controlados incluyendo la configuración del SISTEMA. |

## Qué skill de cláusula cubre cada fila (a la fecha de esta skill)

| Subcláusula | Skill que la cubre |
|---|---|
| 8.1.1 | Pendiente de migrar (Listado de Ítems de Configuración) |
| 8.1.2 | `iec62304-8-1-2-inventario-soup` |
| 8.1.3 | Pendiente de migrar |
| 8.2.1–8.2.4 | `gestion-cambios-iec62304-8-2` (ya opera vía Jira, fuera de este mecanismo de sobre/evidencia) |
| 8.3 | Pendiente de migrar |

Que una fila no tenga skill todavía no es un error de esta skill de Salida -- el mapa se llena a
medida que se migran o construyen las demás skills de cláusula. Esa es justamente la utilidad de
precargarlo: la brecha es visible desde el principio.
