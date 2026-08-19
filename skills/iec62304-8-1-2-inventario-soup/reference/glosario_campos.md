# Glosario de campos del Inventario de SOUP

Condensado de `Glosario_SOUP_Campos_y_Categorías.docx` (base de conocimiento original del
GPT_8.1.2_InventarioSOUP). Usar para saber exactamente qué preguntarle al usuario por cada campo,
y qué tipo de respuesta es válida.

| Campo | Qué es | Ejemplo |
|---|---|---|
| Componente | Nombre del componente tal como se identifica en el sistema o en la documentación del proveedor. | "OpenSSL", "Firmware Pace v2.6" |
| Origen | Categoría de adquisición o creación (ver `clasificacion_soup.md`, tabla 2). | "Open Source con licencia explícita" |
| Fabricante | Entidad responsable del desarrollo: empresa, comunidad open source, o equipo interno. | "OpenSSL Foundation", "equipo interno" |
| Versión | Identificador de versión del fabricante, o el que define el equipo que lo mantiene. | "3.0.12" |
| Propósito | Función principal que cumple el componente dentro del sistema del producto médico. | "Cifrado de comunicación con la estación base" |
| Riesgos conocidos | Vulnerabilidades, limitaciones o efectos secundarios identificados en su uso. | "CVE-2023-XXXX sin parchear en la versión actual" |
| Documento fuente | Referencia documental que respalda el uso: manual, ficha técnica, licencia, evaluación de riesgos. | "Manual del compilador v4.2, sección 3" |
| Uso en módulo/sistema | Parte específica del sistema donde se usa el componente. | "Firmware principal, módulo de temporización" |
| Fecha de inclusión | Fecha en que el componente fue incorporado oficialmente al sistema. | "2024-03-15" |
| Referencia de Origen | Ruta o enlace desde donde se obtuvo: URL, repositorio, o mención del dispositivo. | "https://github.com/openssl/openssl" |

**Regla de completitud (heredada del prompt GPT original):** si el usuario no tiene un dato a mano,
no se deja el campo vacío ni se inventa un valor — se marca `[Por completar]` y se sigue adelante.
El script `scripts/fill_inventario_soup.py` aplica esta regla automáticamente sobre cualquier campo
ausente o vacío al generar el `.xlsx`.
