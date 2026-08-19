# Estándar de versionado de Ítems de Configuración

Fuente: `Estandar_Versionado.docx` (PID 6266) -- reproducido tal cual, es la convención que la
subcláusula 8.1.1 exige aplicar a las VERSIONES de cada elemento de configuración.

## Convención

```
vX.Y-Z
```

- **X** -- versión mayor: cambio significativo de arquitectura o requisitos.
- **Y** -- versión menor: nuevas funcionalidades o mejoras.
- **Z** -- revisión de línea base: auditoría, entrega o revisión interna.

Ejemplo: `v2.1-3` → segunda versión mayor, primer menor, tercera revisión.

## Reglas

1. Cada entrega oficial debe registrar su versión en la Lista Maestra de Ítems de Configuración.
2. Los artefactos documentales y binarios deben incluir el número de versión en el nombre de
   archivo (ver `esquema_identificacion.md` -- el nombre completo de un ítem puede incorporar la
   versión, como en `BIN_RLS_PaceStar_v1.0-0.hex`).
3. El cambio de versión mayor requiere acta de aprobación del equipo de proyecto.
4. Todas las líneas base deben registrarse en el historial de configuración (subcláusula 8.3).

El script de esta skill valida que toda `Versión` declarada siga el patrón `vX.Y-Z` -- un valor
como "1.0" o "versión 1" se rechaza, no se acepta y se "arregla" silenciosamente.
