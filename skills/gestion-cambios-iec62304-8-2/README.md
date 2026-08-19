# gestion-cambios-iec62304-8-2

Orquesta el circuito completo de control de cambios de software médico que exige la cláusula 8.2
de IEC 62304, gestionando cada solicitud de cambio como un Issue de Jira. Cubre las cinco
sub-cláusulas del ciclo (8.2.1 Solicitud, 8.2.1 Aprobación, 8.2.2 Implementación, 8.2.3
Verificación, 8.2.4 Trazabilidad) mediante cinco módulos operativos, usando el campo **Status**
del Issue (gobernado por un workflow real de Jira) para modelar el estado del cambio, y los
comentarios del Issue como bitácora auditable.

## Cuándo se activa

Cuando el usuario menciona "gestión de cambios", "control de cambios", "solicitud de cambio",
"SCR", "RFC", "cláusula 8.2", "aprobar/verificar un cambio", "matriz de trazabilidad", o necesita
registrar, aprobar, implementar o verificar una modificación de software médico de forma
auditable usando Jira.

## Entradas

- `cloudId` y proyecto de Jira donde se gestionan los cambios (PoC de referencia: proyecto
  `CM82`).
- Nombre del producto/software y Elementos de Configuración con su clasificación IEC 62304
  (Clase A/B/C).
- Rol del usuario (determina si puede aprobar según la clase del cambio).
- Según el módulo: descripción del problema/mejora (Solicitud), decisión y análisis de impacto
  (Aprobación), resumen técnico + referencia a commit/PR (Implementación), resultados de pruebas
  (Verificación), o filtros JQL (Trazabilidad).

## Salidas

- Issues de Jira que avanzan por el workflow: Pendiente de aprobación → Aprobado, pendiente de
  implementación → Implementado, pendiente de verificación → En Verificación → Cerrado (o
  Rechazado / Rechazado, pendiente de corregir).
- Comentarios en cada Issue con la evidencia de cada módulo.
- Matriz de trazabilidad consolidada (Módulo 5), como documento Markdown puntual si se pide.

## Regla clave

Es asistencia, no la aprobación: los comentarios de aprobación y verificación se redactan como
borrador para que la persona autorizada los confirme — nunca se da por aprobado o verificado un
cambio porque el usuario lo pidió de forma casual.

## Relación con otras skills

Analizada como base del rediseño multi-agente en
`agentes-lab/02_proyectos/asistente_gestion_cambios/` (fuera de este repo). No comparte el sobre
de evidencia JSON de la suite 8.1.x — opera directamente sobre Jira en vez de generar un `.xlsx`
vía [`iec62304-salida-trazabilidad`](../iec62304-salida-trazabilidad/).

## Archivos

- `assets/plantilla_solicitud.md`, `assets/plantilla_aprobacion.md`,
  `assets/plantilla_implementacion.md`, `assets/plantilla_verificacion.md` — estructura del
  contenido que se pega en la description o los comentarios del Issue en cada módulo.
- `assets/plantilla_matriz_trazabilidad.md` — estructura del documento de trazabilidad (Módulo 5).
