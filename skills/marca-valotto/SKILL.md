---
name: marca-valotto
description: "Identidad de marca personal de Víctor Valotto (\"Profundidad\" — \"La calma es la que baja más hondo\"). Usar SIEMPRE que se cree o diseñe cualquier material que vaya a llevar la marca personal de Víctor: tarjetas, presentaciones, portadas, perfiles de redes sociales, sitios web, firmas de email, papelería, merchandising, o cualquier pieza visual donde Víctor pida 'mi marca', 'mi logo', 'mi identidad', 'mi símbolo VV' o similar. También usar como guía de voz/tono cuando Víctor pida escribir textos 'con mi marca' o 'que suene a mi marca personal' (bios, presentaciones personales, descripciones de perfil). Incluye paleta de color, tipografías, el símbolo VV (con sus variantes para fondo claro/oscuro e ícono), y principios de voz. Nota: esta marca comparte paleta y tipografía con la colección 'SOLID Ilustrado' — consultar también si se trabaja en esa colección."
---

# Marca personal — Víctor Valotto

Identidad de marca bajo el concepto **"Profundidad"**, con tagline **"La calma es la que baja más hondo."**

Para el detalle completo (paleta con códigos hex, tipografías, principios de voz, reglas de uso del símbolo y cómo aplicarla a otros materiales como "SOLID Ilustrado"), leer `references/brand-board.md`.

## Resumen rápido

- **Color principal:** `#2D6E8E` (azul medio/plano) — también usado en "SOLID Ilustrado" como color de SRP.
- **Profundidad/tinta:** `#0B2C42`. **Superficie:** `#6FB6D9` / `#8FC6E3`. **Acento "calma":** `#E2933B` (ámbar, usar con moderación). **Papel:** `#FBF7EF`.
- **Tipografías:** Lora (títulos/reflexiones), Poppins (cuerpo), JetBrains Mono (código/técnico).
- **Voz:** serena en la superficie, con filo en la profundidad. Frases que descienden, no que sobrevuelan. Una metáfora de un mundo para iluminar otro. Terminar en tensión, no en moño cerrado.

## Símbolo (assets/)

Monograma VV ondulado, terminaciones en punta, gradiente de profundidad, con un punto ámbar como firma constante.

- `assets/simbolo-claro.svg` — versión completa, para fondos claros.
- `assets/simbolo-oscuro.svg` — versión completa, gradiente invertido, para fondos oscuros.
- `assets/icono.svg` — versión minimalista (sin onda ni sonda), para usos chicos: avatares, favicons, sellos.

Mantener proporciones originales. No agregar sombras ni efectos 3D.

## Tipografías (assets/)

JetBrains Mono incluida (`JetBrainsMono-Regular.ttf`, `JetBrainsMono-Bold.ttf`, `JetBrainsMono-Italic.ttf`) para usar en @font-face al generar HTML/PDF. Lora y Poppins están disponibles como fuentes del sistema (Google Fonts instaladas localmente) — referenciar con `local('Lora')` / `local('Poppins')`.

## Cómo aplicar esta skill

1. Leer `references/brand-board.md` antes de diseñar cualquier pieza nueva.
2. Usar la paleta y tipografías indicadas como base de cualquier sistema de diseño nuevo.
3. Incorporar el símbolo (`assets/icono.svg` para espacios chicos, `simbolo-claro.svg`/`simbolo-oscuro.svg` para portadas/banners) cuando la pieza sea de marca personal o lleve firma de autor.
4. Si se está escribiendo texto (bio, presentación, post), aplicar los principios de voz de la sección 3 del brand board.
5. Si la pieza es parte de la colección "SOLID Ilustrado" u otro material técnico de Víctor, mantener la coherencia de paleta/tipografía descripta en la sección 7 del brand board.
