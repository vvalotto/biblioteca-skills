# Clasificación de componentes SOUP

Condensado de `Clasificación_SOUP_BaseConocimiento.docx` (base de conocimiento original del
GPT_8.1.2_InventarioSOUP). Usar como criterio para asignar la categoría (`Tipo de SOUP`, que
determina en qué hoja del inventario va cada componente) y el origen de cada componente relevado.

## 1. Categoría funcional (determina la hoja del inventario)

| Categoría | Descripción | Ejemplos |
|---|---|---|
| SOUP de base / plataforma | Software que actúa como entorno operativo, soporte o middleware para el sistema. | Sistema operativo embebido, JVM, .NET Core, contenedores (Docker), servicios de red |
| SOUP de utilidad / herramienta | Aplicaciones o scripts usados en desarrollo o mantenimiento, que no forman parte del software final. | Scripts de empaquetado, herramientas de análisis estático, editores de firmware |
| Bibliotecas de terceros (públicas) | Componentes integrados al código fuente, de comunidades o proyectos open source con licencia conocida. | NumPy, Boost, zlib, React |
| Bibliotecas de terceros (propietarias) | Componentes licenciados a la organización, no disponibles públicamente o bajo condiciones restrictivas. | SDKs de fabricantes de hardware, módulos cerrados |
| Componentes internos reutilizados | Software creado por la propia empresa/equipo en proyectos anteriores, sin proceso de validación como parte del sistema actual. | Módulo de logging interno, librería de cifrado propia |
| Plugins / Drivers / Firmware externo | Software auxiliar que se acopla al sistema, provisto por un proveedor externo. | Drivers USB, firmware de sensores, módulos Bluetooth |

## 2. Origen (campo "Origen" dentro de cada fila, no determina la hoja)

| Categoría de origen | Descripción | Ejemplos |
|---|---|---|
| Open Source con licencia explícita | Código público con licencia compatible (MIT, BSD, Apache, etc.). | Pandas, SQLite |
| Open Source con licencia ambigua o desconocida | Código sin trazabilidad clara ni revisión legal (foros, GitHub sin atribución). | Fragmentos sin licencia declarada |
| Software comercial con contrato / licencia | Adquirido con términos legales de uso bien definidos. | LabVIEW Runtime, MATLAB Compiler Runtime |
| Software desarrollado por terceros contratados | Entregado por proveedores o freelancers externos al equipo. | Driver personalizado, integración de protocolo |
| Software heredado / interno sin documentación completa | Reutilizado sin pruebas o validación formal, origen poco claro. | Módulos escritos hace años sin historial de versiones |

**Regla de asignación:** todo componente relevado necesita una categoría funcional (de la tabla 1,
define la hoja) y un origen (de la tabla 2, va en el campo "Origen" de la fila). Si el usuario da un
componente sin decir a qué categoría pertenece, proponé la que mejor calce según estas definiciones
y confirmá antes de registrarlo — no asumas en silencio, especialmente en el límite entre
"biblioteca pública" y "componente interno reutilizado", que se confunde seguido.
