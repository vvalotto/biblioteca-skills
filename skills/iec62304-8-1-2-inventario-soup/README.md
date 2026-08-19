# iec62304-8-1-2-inventario-soup

Asistente de la subcláusula 8.1.2 de IEC 62304: releva y clasifica los componentes de software de
terceros (SOUP — Software Of Unknown Provenance) usados en un producto médico: bibliotecas,
sistemas operativos embebidos, drivers, firmware externo, SDKs, software heredado.

## Cuándo se activa

Cuando el usuario menciona "SOUP", "inventario SOUP", "software de origen desconocido",
"componentes de terceros", "cláusula 8.1.2", o necesita registrar librerías, drivers, firmware
externo o SDKs de un sistema de software médico.

## Entradas

- `contexto_<slug>.json` del proyecto, producido por
  [`contextualizacion-proyecto`](../contextualizacion-proyecto/) — obligatorio; se rechaza si la
  clasificación de riesgo sigue "Aún no definida".
- Componentes relevados en conversación: nombre, categoría funcional, origen, fabricante,
  versión, propósito, riesgos conocidos, documento fuente, uso en módulo/sistema.

## Salidas

- `evidencia_soup_<Proyecto>.json` — sobre de evidencia genérico, que luego procesa
  [`iec62304-salida-trazabilidad`](../iec62304-salida-trazabilidad/) para producir
  `Inventario_SOUP_<Proyecto>.xlsx` y actualizar `Trazabilidad_<Proyecto>.xlsx`.

## Regla clave

El resultado tiene que poder usarse tal cual como evidencia de cumplimiento — no se genera
contenido de relleno ni se inventan valores para "completar". Un origen ambiguo se documenta como
tal, no se maquilla.

## Relación con otras skills

Sigue el patrón de 5 capas de la suite: lee el contexto de `contextualizacion-proyecto` y entrega
su sobre a `iec62304-salida-trazabilidad`, sin generar el `.xlsx` final por su cuenta.

## Archivos

- `scripts/construir_evidencia_soup.py` — lee el contexto, releva y valida los componentes, y
  genera el sobre de evidencia.
- `reference/clasificacion_soup.md` — seis categorías funcionales y cinco categorías de origen.
- `reference/glosario_campos.md` — definición de cada campo del inventario.
- `reference/ejemplos_precedentes.md` — casos reales del PID 6266.
- `assets/Plantilla_Inventario_SOUP.xlsx` — plantilla original del GPT (referencia de layout,
  no un input obligatorio del script).
