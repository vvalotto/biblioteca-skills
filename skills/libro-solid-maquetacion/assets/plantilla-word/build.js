const fs = require("fs");
const {
  Document, Packer, Paragraph, TextRun, HeadingLevel, AlignmentType,
  Header, Footer, ImageRun, PageNumber, PageBreak, BorderStyle,
  Table, TableRow, TableCell, WidthType, ShadingType, TabStopType, TabStopPosition,
  VerticalAlign, TableOfContents,
  HorizontalPositionRelativeFrom, HorizontalPositionAlign,
  VerticalPositionRelativeFrom, VerticalPositionAlign, TextWrappingType,
} = require("docx");

// ---------- Paleta "Profundidad" (marca-valotto) — colores verificados sobre
// cap10_costo_p03.pdf (medición de píxeles) y sobre gen_base.py del sistema de
// maquetación de libros. ----------
const COLOR = {
  deep:      "0B2C42", // titulo de sección (h2), letra capitular
  principal: "2D6E8E", // azul de marca (SRP en SOLID Ilustrado)
  paper:     "FBF7EF", // fondo de página
  ink:       "102A3A", // texto de cuerpo
  rule:      "D6E4EC", // líneas divisorias / bordes
  sky:       "6FB6D9", // header, subtítulos h3, título de sección en sidebar
  amber:     "E2933B", // número de página, etiquetas NOTA/REFLEXIÓN, número de sección
  mist:      "8FC6E3", // texto sobre fondo oscuro (código)
  codeShade: "ECEAE1", // aproximación de rgba(11,44,66,0.06) sobre el papel — código inline
  calloutBg: "F1EFE8", // aproximación de rgba(11,44,66,0.04) sobre el papel — caja "En la terminal"
  white:     "FFFFFF",
};

const FONT = {
  titulos: "Lora",
  cuerpo:  "Poppins",
  codigo:  "JetBrains Mono",
};

// Variables de "libro" (equivalentes a BOOK_TITLE / RUNNING de gen_base.py)
const BOOK_TITLE = "TÍTULO DEL DOCUMENTO";
const CHAPTER_REF = "Cap. 00 — Nombre del capítulo";

const iconoPng = fs.readFileSync("assets/icono.png");
const waveP = fs.readFileSync("assets/cover-wave.png");

// ---------- Helpers ----------

function bodyPara(text, opts = {}) {
  return new Paragraph({
    spacing: { after: 160, line: 300 },
    alignment: opts.align || AlignmentType.JUSTIFIED,
    children: [
      new TextRun({
        text,
        font: FONT.cuerpo,
        size: 19,
        color: COLOR.ink,
        italics: opts.italics || false,
        bold: opts.bold || false,
      }),
    ],
  });
}

function sectionHeading(text) {
  return new Paragraph({
    spacing: { before: 260, after: 160 },
    border: { bottom: { style: BorderStyle.SINGLE, size: 12, color: COLOR.amber, space: 4 } },
    children: [new TextRun({ text, font: FONT.titulos, size: 26, bold: true, color: COLOR.deep })],
  });
}

function subsectionHeading(text) {
  return new Paragraph({
    spacing: { before: 200, after: 120 },
    children: [new TextRun({ text, font: FONT.titulos, size: 21, bold: true, color: COLOR.sky })],
  });
}

function inlineCode(text) {
  return new TextRun({
    text,
    font: FONT.codigo,
    size: 18,
    color: COLOR.deep,
    shading: { type: ShadingType.CLEAR, fill: COLOR.codeShade, color: "auto" },
  });
}

function mixedPara(segments) {
  const children = segments.map(seg => seg.code
    ? inlineCode(seg.text)
    : new TextRun({ text: seg.text, font: FONT.cuerpo, size: 19, color: COLOR.ink }));
  return new Paragraph({ spacing: { after: 160, line: 300 }, alignment: AlignmentType.JUSTIFIED, children });
}

function sidebarBlock(label, paragraphs) {
  return [
    new Paragraph({
      spacing: { before: 160, after: 60 },
      border: { top: { style: BorderStyle.SINGLE, size: 4, color: COLOR.rule, space: 4 } },
      children: [new TextRun({
        text: label.toUpperCase(), font: FONT.cuerpo, size: 13, bold: true,
        color: COLOR.amber, characterSpacing: 20,
      })],
    }),
    ...paragraphs.map(p => new Paragraph({
      spacing: { after: 90, line: 260 },
      children: [new TextRun({ text: p, font: FONT.titulos, size: 15, italics: true, color: COLOR.ink })],
    })),
  ];
}

function sidebarNum(num, titulo) {
  return [
    new Paragraph({
      spacing: { after: 20 },
      children: [new TextRun({ text: num, font: FONT.codigo, size: 16, bold: true, color: COLOR.amber })],
    }),
    new Paragraph({
      spacing: { after: 200, line: 260 },
      children: [new TextRun({ text: titulo, font: FONT.titulos, size: 15, italics: true, color: COLOR.sky })],
    }),
  ];
}

function codeBlock(caption, lines) {
  const rows = lines.map(line => new Paragraph({
    spacing: { after: 0 },
    children: [new TextRun({ text: line || " ", font: FONT.codigo, size: 17, color: COLOR.mist })],
  }));
  const [capLabel, ...capRest] = caption.split("—");
  return [
    new Table({
      width: { size: 100, type: WidthType.PERCENTAGE },
      borders: {
        top: { style: BorderStyle.SINGLE, size: 2, color: COLOR.deep },
        bottom: { style: BorderStyle.SINGLE, size: 2, color: COLOR.deep },
        left: { style: BorderStyle.SINGLE, size: 2, color: COLOR.deep },
        right: { style: BorderStyle.SINGLE, size: 2, color: COLOR.deep },
        insideHorizontal: { style: BorderStyle.NONE, size: 0, color: "FFFFFF" },
        insideVertical: { style: BorderStyle.NONE, size: 0, color: "FFFFFF" },
      },
      rows: [
        new TableRow({
          children: [
            new TableCell({
              width: { size: 100, type: WidthType.PERCENTAGE },
              shading: { type: ShadingType.CLEAR, fill: COLOR.deep, color: "auto" },
              margins: { top: 160, bottom: 160, left: 220, right: 220 },
              children: rows,
            }),
          ],
        }),
      ],
    }),
    new Paragraph({
      spacing: { before: 60, after: 200 },
      children: [
        new TextRun({ text: capLabel + "— ", font: FONT.cuerpo, size: 15, bold: true, color: COLOR.amber }),
        new TextRun({ text: capRest.join("—"), font: FONT.cuerpo, size: 15, italics: true, color: COLOR.sky }),
      ],
    }),
  ];
}

// Bloque "En la terminal" / callout de columna principal — réplica de .block-callout:
// fondo F1EFE8 (rgba(11,44,66,0.04) sobre el papel), borde izquierdo sky de 3px,
// etiqueta en mayúsculas sky, cuerpo en JetBrains Mono color ink. A diferencia de
// sidebarBlock() (que va en el margen, sin fondo), este va en la columna principal.
function terminalBlock(label, lines) {
  const bodyParas = lines.map(line => new Paragraph({
    spacing: { after: 20 },
    children: [new TextRun({ text: line, font: FONT.codigo, size: 16, color: COLOR.ink })],
  }));
  return new Table({
    width: { size: 100, type: WidthType.PERCENTAGE },
    borders: {
      top: { style: BorderStyle.NONE, size: 0, color: "FFFFFF" },
      bottom: { style: BorderStyle.NONE, size: 0, color: "FFFFFF" },
      left: { style: BorderStyle.SINGLE, size: 18, color: COLOR.sky },
      right: { style: BorderStyle.NONE, size: 0, color: "FFFFFF" },
      insideHorizontal: { style: BorderStyle.NONE, size: 0, color: "FFFFFF" },
      insideVertical: { style: BorderStyle.NONE, size: 0, color: "FFFFFF" },
    },
    rows: [
      new TableRow({
        children: [
          new TableCell({
            width: { size: 100, type: WidthType.PERCENTAGE },
            shading: { type: ShadingType.CLEAR, fill: COLOR.calloutBg, color: "auto" },
            margins: { top: 140, bottom: 140, left: 220, right: 220 },
            children: [
              new Paragraph({
                spacing: { after: 80 },
                children: [new TextRun({
                  text: label.toUpperCase(), font: FONT.cuerpo, size: 13, bold: true,
                  color: COLOR.sky, characterSpacing: 20,
                })],
              }),
              ...bodyParas,
            ],
          }),
        ],
      }),
    ],
  });
}

function dividerRule() {
  return new Paragraph({
    spacing: { before: 100, after: 200 },
    border: { bottom: { style: BorderStyle.SINGLE, size: 4, color: COLOR.rule, space: 1 } },
    children: [],
  });
}

function sampleTable() {
  const headerCells = ["Etapa", "Entregable", "Responsable"].map(t => new TableCell({
    shading: { type: ShadingType.CLEAR, fill: COLOR.deep, color: "auto" },
    verticalAlign: VerticalAlign.CENTER,
    margins: { top: 100, bottom: 100, left: 150, right: 150 },
    children: [new Paragraph({
      children: [new TextRun({ text: t, font: FONT.cuerpo, size: 18, bold: true, color: COLOR.paper })],
    })],
  }));
  const dataRows = [
    ["Elicitación", "RF_v1.md", "Docente / equipo"],
    ["Atributos de calidad", "RNF_v1.md", "Equipo técnico"],
    ["Arquitectura", "ARQ_v1.md + ADRs", "Arquitecto"],
  ].map(row => new TableRow({
    children: row.map(t => new TableCell({
      shading: { type: ShadingType.CLEAR, fill: COLOR.paper, color: "auto" },
      margins: { top: 90, bottom: 90, left: 150, right: 150 },
      children: [new Paragraph({
        children: [new TextRun({ text: t, font: FONT.cuerpo, size: 18, color: COLOR.ink })],
      })],
    })),
  }));
  return new Table({
    width: { size: 100, type: WidthType.PERCENTAGE },
    columnWidths: [3000, 3600, 2900],
    borders: {
      top: { style: BorderStyle.SINGLE, size: 2, color: COLOR.rule },
      bottom: { style: BorderStyle.SINGLE, size: 2, color: COLOR.rule },
      left: { style: BorderStyle.SINGLE, size: 2, color: COLOR.rule },
      right: { style: BorderStyle.SINGLE, size: 2, color: COLOR.rule },
      insideHorizontal: { style: BorderStyle.SINGLE, size: 2, color: COLOR.rule },
      insideVertical: { style: BorderStyle.SINGLE, size: 2, color: COLOR.rule },
    },
    rows: [new TableRow({ children: headerCells, tableHeader: true }), ...dataRows],
  });
}

// Bloque de página tipo libro — grilla sidebar + columna principal, réplica de
// .page-body { grid-template-columns: 44mm 7mm 1fr }
function pageGrid(sidebarChildren, mainChildren) {
  return new Table({
    width: { size: 100, type: WidthType.PERCENTAGE },
    columnWidths: [2185, 6842],
    borders: {
      top: { style: BorderStyle.NONE, size: 0, color: "FFFFFF" },
      bottom: { style: BorderStyle.NONE, size: 0, color: "FFFFFF" },
      left: { style: BorderStyle.NONE, size: 0, color: "FFFFFF" },
      right: { style: BorderStyle.NONE, size: 0, color: "FFFFFF" },
      insideHorizontal: { style: BorderStyle.NONE, size: 0, color: "FFFFFF" },
      insideVertical: { style: BorderStyle.NONE, size: 0, color: "FFFFFF" },
    },
    rows: [
      new TableRow({
        children: [
          new TableCell({
            width: { size: 2185, type: WidthType.DXA },
            borders: { right: { style: BorderStyle.SINGLE, size: 4, color: COLOR.rule } },
            margins: { right: 200, top: 0, bottom: 0, left: 0 },
            children: sidebarChildren,
          }),
          new TableCell({
            width: { size: 6842, type: WidthType.DXA },
            margins: { left: 260, top: 0, bottom: 0, right: 0 },
            children: mainChildren,
          }),
        ],
      }),
    ],
  });
}

// ---------- Portada (estilo "portada de capítulo" — cap10_costo_p01.pdf) ----------
// Réplica de .chapter-cover: fondo deep a sangre completa, línea vertical ámbar
// tenue a 44mm (misma proporción que el sidebar de las páginas de contenido),
// breadcrumb + rótulo de capítulo, categoría, título, subtítulo, tags y pie.
// Sin ilustración de gráfico ni número gigante de fondo (a pedido).

const AMBER_LINE = "615537"; // rgba(226,147,59,0.4) mezclado sobre --deep
const FOOTER_LINE = "244E68"; // rgba(111,182,217,0.25) mezclado sobre --deep

function coverTag(text, filled) {
  return new TableCell({
    width: { size: 0, type: WidthType.AUTO },
    shading: filled
      ? { type: ShadingType.CLEAR, fill: COLOR.amber, color: "auto" }
      : { type: ShadingType.CLEAR, fill: COLOR.deep, color: "auto" },
    borders: filled
      ? {}
      : {
          top: { style: BorderStyle.SINGLE, size: 4, color: COLOR.sky },
          bottom: { style: BorderStyle.SINGLE, size: 4, color: COLOR.sky },
          left: { style: BorderStyle.SINGLE, size: 4, color: COLOR.sky },
          right: { style: BorderStyle.SINGLE, size: 4, color: COLOR.sky },
        },
    margins: { top: 60, bottom: 60, left: 140, right: 140 },
    children: [new Paragraph({
      children: [new TextRun({
        text, font: FONT.codigo, size: 14, bold: filled,
        color: filled ? COLOR.deep : COLOR.sky,
      })],
    })],
  });
}

function coverTagsRow() {
  return new Table({
    width: { size: 0, type: WidthType.AUTO },
    borders: {
      top: { style: BorderStyle.NONE, size: 0, color: "FFFFFF" },
      bottom: { style: BorderStyle.NONE, size: 0, color: "FFFFFF" },
      left: { style: BorderStyle.NONE, size: 0, color: "FFFFFF" },
      right: { style: BorderStyle.NONE, size: 0, color: "FFFFFF" },
      insideHorizontal: { style: BorderStyle.NONE, size: 0, color: "FFFFFF" },
      insideVertical: { style: BorderStyle.NONE, size: 0, color: "FFFFFF" },
    },
    rows: [new TableRow({
      children: [
        coverTag("Tema principal", true),
        new TableCell({ width: { size: 100, type: WidthType.DXA }, borders: {}, children: [new Paragraph({})] }),
        coverTag("Subtema A", false),
        new TableCell({ width: { size: 100, type: WidthType.DXA }, borders: {}, children: [new Paragraph({})] }),
        coverTag("Subtema B", false),
      ],
    })],
  });
}

const coverMainContent = [
  new Paragraph({
    spacing: { after: 100 },
    children: [new TextRun({
      text: "Parte I · Nombre de la parte", font: FONT.cuerpo, size: 15,
      color: COLOR.mist, characterSpacing: 12,
    })],
  }),
  new Paragraph({
    spacing: { after: 900 },
    children: [new TextRun({
      text: "CAPÍTULO 00", font: FONT.codigo, size: 16, color: COLOR.amber, characterSpacing: 20,
    })],
  }),
  new Paragraph({
    spacing: { after: 220 },
    children: [new TextRun({
      text: "CATEGORÍA", font: FONT.codigo, size: 18, color: COLOR.sky, characterSpacing: 24,
    })],
  }),
  new Paragraph({
    spacing: { after: 320, line: 260 },
    children: [new TextRun({ text: BOOK_TITLE, font: FONT.titulos, size: 60, bold: true, color: COLOR.paper })],
  }),
  new Paragraph({
    spacing: { after: 460, line: 300 },
    children: [new TextRun({
      text: "Subtítulo o descripción breve del documento — reemplazar por el resumen " +
            "real de esta sección o capítulo.",
      font: FONT.cuerpo, size: 19, color: COLOR.mist,
    })],
  }),
  coverTagsRow(),
  new Paragraph({ spacing: { before: 4200 }, children: [] }),
  new Paragraph({
    border: { top: { style: BorderStyle.SINGLE, size: 4, color: FOOTER_LINE, space: 8 } },
    tabStops: [{ type: TabStopType.RIGHT, position: TabStopPosition.MAX }],
    children: [
      new TextRun({ text: BOOK_TITLE, font: FONT.cuerpo, size: 15, italics: true, color: COLOR.mist }),
      new TextRun({ text: "\tVíctor Valotto", font: FONT.titulos, size: 16, color: COLOR.sky }),
    ],
  }),
];

// Olas decorativas de fondo (opacidad baja), ancladas a la página, detrás del texto
const coverWaveParagraph = new Paragraph({
  children: [
    new ImageRun({
      type: "png",
      data: waveP,
      transformation: { width: 620, height: 155 },
      floating: {
        horizontalPosition: { relative: HorizontalPositionRelativeFrom.PAGE, align: HorizontalPositionAlign.CENTER },
        verticalPosition: { relative: VerticalPositionRelativeFrom.PAGE, align: VerticalPositionAlign.BOTTOM },
        wrap: { type: TextWrappingType.NONE },
        behindDocument: true,
      },
    }),
  ],
});

// Tabla a sangre completa: columna angosta (línea ámbar) + columna principal.
// Fila con altura mínima = alto de página para pintar el fondo deep completo.
const portada = [
  new Table({
    width: { size: 100, type: WidthType.PERCENTAGE },
    columnWidths: [2495, 9412],
    borders: {
      top: { style: BorderStyle.NONE, size: 0, color: "FFFFFF" },
      bottom: { style: BorderStyle.NONE, size: 0, color: "FFFFFF" },
      left: { style: BorderStyle.NONE, size: 0, color: "FFFFFF" },
      right: { style: BorderStyle.NONE, size: 0, color: "FFFFFF" },
      insideHorizontal: { style: BorderStyle.NONE, size: 0, color: "FFFFFF" },
      insideVertical: { style: BorderStyle.NONE, size: 0, color: "FFFFFF" },
    },
    rows: [
      new TableRow({
        cantSplit: true,
        height: { value: 16840, rule: "atLeast" },
        children: [
          new TableCell({
            width: { size: 2495, type: WidthType.DXA },
            shading: { type: ShadingType.CLEAR, fill: COLOR.deep, color: "auto" },
            borders: { right: { style: BorderStyle.SINGLE, size: 4, color: AMBER_LINE } },
            margins: { top: 0, bottom: 0, left: 0, right: 0 },
            children: [new Paragraph({})],
          }),
          new TableCell({
            width: { size: 9412, type: WidthType.DXA },
            shading: { type: ShadingType.CLEAR, fill: COLOR.deep, color: "auto" },
            margins: { top: 794, bottom: 0, left: 510, right: 907 },
            children: [coverWaveParagraph, ...coverMainContent],
          }),
        ],
      }),
    ],
  }),
];

// ---------- Índice ----------

const indice = [
  new Paragraph({
    heading: HeadingLevel.HEADING_1,
    children: [new TextRun({ text: "Índice", font: FONT.titulos, color: COLOR.deep, bold: true })],
  }),
  new TableOfContents("Índice", { hyperlink: true, headingStyleRange: "1-3" }),
];

// ---------- Cuerpo — página tipo libro (sidebar + columna principal) ----------

const sidebar1 = [
  ...sidebarNum("1.1", "Título de la sección"),
  ...sidebarBlock("Nota", [
    "Este es un bloque de nota lateral — equivalente a sb_nota del sistema de " +
    "maquetación de libros. Sin caja de fondo, solo la línea superior fina y la " +
    "etiqueta en ámbar.",
  ]),
];

const main1 = [
  sectionHeading("1. Título de sección principal"),
  bodyPara(
    "Este es un párrafo de cuerpo estándar. Usa Poppins como tipografía, color de " +
    "tinta cálida y justificación completa — el mismo criterio que la colección " +
    "“SOLID Ilustrado” y el sistema de maquetación de libros."
  ),
  subsectionHeading("Subtítulo de ejemplo"),
  bodyPara(
    "Un párrafo bajo un subtítulo (h3), que en este sistema usa el celeste de marca, " +
    "sin subrayado — igual que “Fragilidad”, “Inmovilidad” o “Viscosidad” en la " +
    "página de referencia."
  ),
  mixedPara([
    { text: "Un párrafo puede incluir " },
    { text: "código inline", code: true },
    { text: " con fondo sombreado y tipografía monoespaciada, tal como aparece en el cuerpo del libro." },
  ]),
];

const sidebar2 = [
  ...sidebarNum("1.2", "Bloque de código"),
  ...sidebarBlock("Para recordar", [
    "Los bloques de código extensos van en un recuadro aparte, con fondo oscuro y " +
    "epígrafe debajo.",
  ]),
];

const main2 = [
  subsectionHeading("Bloque destacado — En la terminal"),
  terminalBlock("En la terminal", [
    "git clone https://github.com/usuario/repositorio.git",
    "cd repositorio",
  ]),
  new Paragraph({ spacing: { after: 160 }, children: [] }),
  subsectionHeading("Bloque de código"),
  ...codeBlock("Lista 1.1 — Ejemplo de bloque de código", [
    "class Profundidad:",
    "    def __init__(self, calma: bool):",
    "        self.calma = calma",
    "",
    "    def bajar(self) -> str:",
    "        return \"con filo\" if self.calma else \"a la deriva\"",
  ]),
  subsectionHeading("Tabla de ejemplo"),
  sampleTable(),
];

const sidebar3 = [
  ...sidebarNum("1.3", "Cierre de sección"),
  ...sidebarBlock("Reflexión", [
    "Un bloque de reflexión de cierre — equivalente a sb_reflexion, para terminar " +
    "en tensión y no en un moño cerrado.",
  ]),
];

const main3 = [
  dividerRule(),
  bodyPara(
    "Párrafo de cierre de la sección, antes de pasar a la siguiente. Reemplazá el " +
    "contenido de este bloque de dos columnas por el texto real del documento, " +
    "manteniendo la proporción sidebar / columna principal."
  ),
];

const cuerpo = [
  pageGrid(sidebar1, main1),
  new Paragraph({ spacing: { after: 200 }, children: [] }),
  pageGrid(sidebar2, main2),
  new Paragraph({ spacing: { after: 200 }, children: [] }),
  pageGrid(sidebar3, main3),
];

// ---------- Header y Footer ----------

const header = new Header({
  children: [
    new Paragraph({
      tabStops: [{ type: TabStopType.RIGHT, position: TabStopPosition.MAX }],
      border: { bottom: { style: BorderStyle.SINGLE, size: 4, color: COLOR.rule, space: 4 } },
      children: [
        new TextRun({
          text: CHAPTER_REF.toUpperCase(),
          font: FONT.cuerpo, size: 14, bold: true, color: COLOR.sky, characterSpacing: 15,
        }),
        new TextRun({ text: "\t", font: FONT.cuerpo }),
        new TextRun({ children: ["Pág. ", PageNumber.CURRENT], font: FONT.cuerpo, size: 16, bold: true, color: COLOR.amber }),
      ],
    }),
  ],
});

const footer = new Footer({
  children: [
    new Paragraph({
      border: { top: { style: BorderStyle.SINGLE, size: 4, color: COLOR.rule, space: 4 } },
      children: [
        new TextRun({ text: BOOK_TITLE, font: FONT.cuerpo, size: 13, color: COLOR.sky }),
        new TextRun({ text: "   •   ", font: FONT.cuerpo, size: 13, bold: true, color: COLOR.amber }),
        new TextRun({ text: CHAPTER_REF, font: FONT.codigo, size: 13, color: COLOR.sky }),
      ],
    }),
  ],
});

const emptyHeaderFooter = {
  header: new Header({ children: [new Paragraph({ children: [] })] }),
  footer: new Footer({ children: [new Paragraph({ children: [] })] }),
};

// ---------- Documento ----------

const doc = new Document({
  creator: "Víctor Valotto",
  title: "Plantilla — Marca Profundidad (estilo libro)",
  background: { color: COLOR.paper },
  styles: {
    default: {
      document: {
        run: { font: FONT.cuerpo, size: 19, color: COLOR.ink },
        paragraph: { spacing: { line: 300 } },
      },
    },
    paragraphStyles: [
      {
        id: "Heading1",
        name: "Heading 1",
        basedOn: "Normal",
        next: "Normal",
        quickFormat: true,
        run: { font: FONT.titulos, size: 26, bold: true, color: COLOR.deep },
        paragraph: {
          spacing: { before: 260, after: 160 },
          outlineLevel: 0,
          border: { bottom: { style: BorderStyle.SINGLE, size: 12, color: COLOR.amber, space: 4 } },
        },
      },
      {
        id: "Heading2",
        name: "Heading 2",
        basedOn: "Normal",
        next: "Normal",
        quickFormat: true,
        run: { font: FONT.titulos, size: 21, bold: true, color: COLOR.sky },
        paragraph: { spacing: { before: 200, after: 120 }, outlineLevel: 1 },
      },
      {
        id: "Heading3",
        name: "Heading 3",
        basedOn: "Normal",
        next: "Normal",
        quickFormat: true,
        run: { font: FONT.cuerpo, size: 19, bold: true, color: COLOR.ink },
        paragraph: { spacing: { before: 160, after: 100 }, outlineLevel: 2 },
      },
    ],
  },
  sections: [
    {
      properties: {
        page: {
          size: { width: 11907, height: 16840 },
          margin: { top: 0, bottom: 0, left: 0, right: 0, header: 0, footer: 0 },
        },
        titlePage: true,
      },
      headers: emptyHeaderFooter,
      footers: emptyHeaderFooter,
      children: portada,
    },
    {
      properties: {
        page: {
          size: { width: 11907, height: 16840 },
          margin: { top: 1440, bottom: 1440, left: 1440, right: 1440 },
        },
        titlePage: true,
      },
      headers: emptyHeaderFooter,
      footers: emptyHeaderFooter,
      children: indice,
    },
    {
      properties: {
        page: {
          size: { width: 11907, height: 16840 },
          margin: { top: 1440, bottom: 1440, left: 1440, right: 1440 },
        },
      },
      headers: { default: header },
      footers: { default: footer },
      children: cuerpo,
    },
  ],
});

Packer.toBuffer(doc).then(buf => {
  fs.writeFileSync("plantilla-profundidad.docx", buf);
  console.log("listo");
});
