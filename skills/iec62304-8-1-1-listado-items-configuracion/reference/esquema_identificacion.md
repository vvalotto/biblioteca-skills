# Esquema de identificación de Ítems de Configuración

Fuente: `Plan_de_CM.docx` (PID 6266), sección "Nomenclatura de los Ítems de Configuración", y
`Estructura_Carpetas_Documentales.docx`. Esto es lo que la subcláusula 8.1.1 exige literalmente:
"El FABRICANTE debe establecer un esquema para la identificación única de los ELEMENTOS DE
CONFIGURACIÓN y sus VERSIONES" -- este documento es ese esquema, y el script de esta skill lo
**valida**, no solo lo describe: un ítem que no sigue esta convención no es evidencia de
cumplimiento, es una lista cualquiera.

## Convención de nomenclatura

```
TIPO_PROCESO_Nombre_del_Item_de_Configuracion
```

- **TIPO** -- acrónimo de 3-4 letras que indica el tipo de activo (ver tabla abajo).
- **PROCESO** -- acrónimo de 3-4 letras que indica la etapa del ciclo de vida que impulsa la
  generación del ítem (ver tabla abajo).
- **Nombre_del_Item_de_Configuracion** -- nombre claro del contenido, sin abreviaturas crípticas,
  palabras separadas por guión bajo.

Ejemplos reales (proyecto Marcapasos PaceStar): `DOC_PLN_Plan_CM.docx`, `SRC_IMP_main.c`,
`SPT_VRF_test_runner.py`, `BIN_RLS_PaceStar_v1.0-0.hex`.

## Tipos de ítem (TIPO)

Del prompt original: "código fuente, ejecutables, librerías, configuraciones, scripts y
documentación técnica". De estos seis, los casos reales completados (Marcapasos, Holter GBI-3SM)
solo usaron cuatro -- **LIB y CFG no tienen precedente real todavía**, se incluyen porque están
en el material fuente, no porque se hayan usado.

| Acrónimo | Tipo | Precedente real |
|---|---|---|
| DOC | Documento | Sí (Marcapasos, Holter) |
| SRC | Código fuente | Sí (Marcapasos, Holter) |
| SPT | Script | Sí (Marcapasos) |
| BIN | Ejecutable / binario | Sí (Marcapasos, Holter) |
| LIB | Biblioteca / librería | No -- mencionado en el prompt original, sin caso real todavía |
| CFG | Archivo de configuración | No -- mencionado en el prompt original, sin caso real todavía |

## Procesos del ciclo de vida (PROCESO)

Mapeo directo a las 8 carpetas de `Estructura_Carpetas_Documentales.docx`:

| Acrónimo | Carpeta / etapa | Precedente real |
|---|---|---|
| PLN | 01_Planificacion | Sí (`DOC_PLN_Plan_CM.docx`) |
| REQ | 02_Requerimientos | Sí (`DOC_REQ_ERS_Requerimientos_Software.docx`) |
| DSN | 03_Diseno | Sí (`DOC_DSN_Arquitectura_Sistema.docx`) |
| IMP | 04_Implementacion | Sí (`SRC_IMP_main.c`) |
| VRF | 05_Verificacion | Sí (`SPT_VRF_test_runner.py`) |
| VAL | 06_Validacion | No -- se infiere por simetría con la estructura de carpetas, sin caso real todavía |
| RLS | 07_Entrega | Sí (`BIN_RLS_PaceStar_v1.0-0.hex`) |
| MNT | 08_Mantenimiento | Sí (`DOC_MNT_Historial_Cambios.docx`) |

## Por qué importa esto y no es un detalle de formato

La Lista Maestra de Ítems de Configuración es la evidencia de que el esquema existe y se aplica
consistentemente. Un ítem con un nombre que no sigue `TIPO_PROCESO_Nombre` no demuestra
identificación única -- demuestra que el proyecto tiene una lista de archivos, que es distinto.
Por eso el script valida el patrón del nombre contra `TIPO` y `PROCESO` declarados, no confía en
que el usuario lo haya tipeado bien.
