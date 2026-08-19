# Marca personal — Víctor Valotto
## Brand board de referencia

---

## 1. Concepto

**Profundidad.**

La metáfora ancla de la marca es la apnea (freediving): bajar en calma a un lugar de presión donde la mayoría no aguanta, y volver fortalecido. Aplica por igual al pensamiento, al oficio, a la enseñanza y al cuerpo.

La síntesis interna (no para mostrar, pero sí para guiar decisiones): *bajar a donde otros no aguantan, en calma, y volver con algo que dure.*

Esto conecta:
- **Antifragilidad** (Taleb) — el estresor que fortalece, no que rompe.
- **Estoicismo** — la serenidad no es ausencia de filo, es el continente que lo vuelve fértil.
- **Apnea** — la habilidad central es la calma bajo presión.
- **Exploración** — moverse entre mundos lejanos (código, filosofía, gestión, escritura, deporte) y conectarlos.

## 2. Tagline

**"La calma es la que baja más hondo."**

Variantes alternativas (usar con criterio, no mezclar varias en una misma pieza):
- "Pensar en profundidad."
- "Bajar hondo. Volver con algo que dure."
- "Donde otros se quedan en la superficie."

## 3. Voz de marca

La voz integra serenidad y filo, como un apneísta: **sereno en la superficie, con filo en la profundidad**. No grita ni provoca por provocar — sostiene la calma mientras lleva a un lugar incómodo, y deja ahí a quien lee, pensando. El filo está en la sustancia, no en el tono.

Principios al escribir como esta marca:

1. **Descender, no sobrevolar.** Una idea bien hundida vale más que diez rozadas. Evitar listas superficiales de "tips"; preferir desarrollar una idea hasta el fondo.
2. **Calma con filo.** Frase serena, tono pausado, pero la sustancia debe incomodar o reordenar algo en quien lee.
3. **Una metáfora de un mundo para iluminar otro.** Marca registrada de la voz: el código explica la vida, la apnea explica el pensar, Séneca explica la arquitectura de software. Buscar activamente este cruce.
4. **Terminar en presión, no en moño.** Cerrar con una pregunta o una tensión abierta, no con una conclusión que cierre todo prolijamente.
5. **Español siempre.** La marca vive en español.

## 4. Paleta de color

| Uso | Color | Hex |
|---|---|---|
| Profundidad / tinta | Azul profundo | `#0B2C42` |
| Color principal de marca | Azul medio (plano) | `#2D6E8E` |
| Superficie / aire | Celeste | `#6FB6D9` |
| Celeste claro (variantes oscuras) | Celeste claro | `#8FC6E3` |
| La calma / el aire que llega al fondo | Ámbar | `#E2933B` |
| Papel / fondo claro | Crema | `#FBF7EF` |
| Texto sobre fondo claro | Tinta cálida | `#102A3A` / `#2B2A28` |

**Nota de continuidad:** `#2D6E8E` es el mismo azul usado como color del principio SRP en la colección "SOLID Ilustrado". Esto crea un hilo visual entre la marca personal y los materiales técnicos — es intencional y debe preservarse en nuevos materiales.

El ámbar (`#E2933B`) es el acento de "calma/aire" — usar con moderación, como punto focal (un detalle, un dato destacado, una llamada a la acción), nunca como color dominante.

## 5. Tipografía

- **Display / títulos / reflexiones:** Lora (serif, con carácter, para momentos de pausa y pensamiento).
- **Cuerpo / texto general:** Poppins (sans-serif geométrica, amigable, legible).
- **Código / datos / detalles técnicos:** JetBrains Mono.

Esta familia tipográfica es la misma que la de "SOLID Ilustrado" — mantenerla coherente entre marca personal y productos.

## 6. Símbolo

Monograma **VV** (iniciales de Víctor Valotto) construido como dos trazos ondulados que se elevan como alas/olas y descienden a un vértice compartido, continuando en un hilo fino que termina en el punto ámbar (la calma que llega al fondo). Todas las terminaciones son en punta (forma de "hoja"/pincelada), sin extremos redondeados — el símbolo es una línea continua de pensamiento, sin quiebres, desde una punta de ala hasta el punto final.

### Variantes (en `assets/`)

- **`simbolo-claro.svg`** — versión completa (onda de superficie + VV + sonda + punto ámbar), gradiente de profundidad claro→oscuro (`#6FB6D9` → `#2D6E8E` → `#0B2C42`). Usar sobre fondos claros (papel crema, blanco).
- **`simbolo-oscuro.svg`** — misma composición con gradiente invertido (`#0B2C42` → `#2D6E8E` → `#8FC6E3`), para fondos oscuros/azul profundo. El punto ámbar permanece igual.
- **`icono.svg`** — versión minimalista (solo el VV ondulado en punta + punto ámbar, sin onda de superficie ni sonda extendida). Usar para avatares, favicons, sellos, espacios chicos.

### Reglas de uso

- Mantener siempre las proporciones del SVG original (no deformar el aspect ratio).
- El círculo ámbar es el único elemento que no cambia entre variantes — funciona como "firma" reconocible incluso a tamaños muy chicos.
- Espacio de resguardo mínimo alrededor del símbolo: aproximadamente el ancho de una de las "alas" de la V.
- No agregar sombras, contornos ni efectos 3D — el símbolo es plano, con el gradiente como único recurso de profundidad.

## 7. Aplicación a materiales existentes

- **"SOLID Ilustrado"** (colección de libritos sobre principios SOLID): ya comparte la paleta base (`#2D6E8E` como azul de SRP) y la familia tipográfica (Lora + Poppins + JetBrains Mono). Al producir nuevos libritos de la colección, considerar incorporar el símbolo VV como sello de autor en la portada o contraportada (por ejemplo, en una esquina, en tamaño pequeño, usando `icono.svg`).
- **Materiales de gestión de proyectos / IEC 62304 / DDD**: aplicar la misma paleta y tipografía como base, ajustando el color de acento por tema (manteniendo `#2D6E8E` y `#0B2C42` como ancla, y permitiendo un acento secundario propio del tema si es necesario — ver lógica de "un color por principio" de SOLID Ilustrado como precedente).
- **Redes sociales / perfil**: usar `icono.svg` como avatar; `simbolo-oscuro.svg` o `simbolo-claro.svg` como portada/banner, con el tagline "La calma es la que baja más hondo." en Lora.
