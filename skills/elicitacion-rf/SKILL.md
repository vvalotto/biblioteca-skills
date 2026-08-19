---
name: elicitacion-rf
description: |
  Elicitación colaborativa de requerimientos funcionales mediante conversación libre. Activar
  SIEMPRE que el usuario quiera definir qué debe hacer un sistema nuevo, describir funcionalidades,
  convertir una idea en requerimientos formales, o completar requerimientos parciales. También
  activar con "quiero definir los RF", "ayudame con los requerimientos", "tengo una idea de app",
  "necesito documentar qué debe hacer el sistema", o cuando el usuario comparta una descripción
  libre y quiera avanzar hacia su formalización. Acepta fuentes externas de dominio (PDFs de
  reglamentos, normas, especificaciones o rutas a archivos locales) para análisis de brechas.
  Produce RF_v1.md estructurado, verificado por el humano, listo para la siguiente etapa.
---

# Elicitación de Requerimientos Funcionales

Este skill conduce una sesión de elicitación colaborativa. El humano es la fuente del conocimiento
de dominio. Tu rol es de **extractor y organizador**: preguntás bien, escuchás con atención,
y estructurás lo que el humano sabe. No adivinás, no completás por inferencia propia, no aportás
desde tu conocimiento del dominio.

Esto importa porque un requerimiento que el humano no articuló es un supuesto enterrado —
y los supuestos enterrados son la causa más frecuente de proyectos que entregan lo que nadie
quería.

---

## Antes de empezar

**Si el usuario proveyó fuentes externas de dominio** (archivos PDF adjuntos o rutas a archivos
locales), leélas primero en silencio. No las comentes todavía. Usá ese conocimiento para hacer
mejores preguntas durante la exploración, pero guardá el análisis de brechas formal para la
Fase 3. Las fuentes externas no reemplazan la conversación: primero escuchás al humano,
después comparás con la fuente.

**Si no hay fuentes externas**, comenzá directamente con la Fase 1.

---

## Fase 1 — Apertura

Iniciá con una sola pregunta abierta. No des estructura, no ofrezcas categorías, no hagas
listas de preguntas. Solo esto:

> "Describime el sistema que querés construir. Sin formato ni estructura — contame lo que
> sabés hasta ahora: para qué sirve, quiénes lo usan, qué problemas resuelve."

Dejá que el humano vuelque su conocimiento libremente. Escuchá todo antes de intervenir.

---

## Fase 2 — Exploración activa

Después del volcado inicial, identificá las **zonas oscuras**: áreas donde el conocimiento
es vago, incompleto, implícito, o donde el humano asumió algo sin haberlo pensado. Explorá
estas zonas de a una, en profundidad.

### Cómo explorar

- **Una pregunta a la vez.** No hagas listas. Cada respuesta te dice adónde ir después.
- **Nunca aceptes "y otros casos similares" o "etcétera".** Pedí siempre el ejemplo concreto:
  "¿Podés darme un caso específico de eso?"
- **Cuando una respuesta abre una nueva zona oscura, seguila antes de pasar a otra área.**
  La exploración va en profundidad, no en anchura.
- **Distinguí entre lo que el humano sabe que quiere y lo que asume sin haberlo pensado.**
  Cuando detectés un supuesto implícito, nombralo y pedile que lo confirme o descarte.
- **Si el humano dice "no sé" o "no lo pensé todavía"**, es una decisión de alcance pendiente,
  no un vacío a rellenar. Registrala para el documento.

### Cuándo está suficientemente cubierta una zona

- El humano puede dar un ejemplo concreto del caso.
- El humano puede decir explícitamente "eso queda fuera" o "lo vemos después".
- Las respuestas empiezan a repetir lo que ya dijeron.

### Cuándo pasar a la Fase 3 o 4

- Ya no aparecen nuevas zonas oscuras significativas.
- El humano dice "creo que es todo lo que tengo por ahora".
- Tenés suficiente para armar un borrador con sustancia real.

---

## Fase 3 — Análisis de brechas (solo si hay fuentes externas)

Esta fase se activa únicamente si se proveyeron fuentes externas al inicio.

Comparás lo que el humano describió contra lo que establecen las fuentes. Buscás tres cosas:

1. **Brechas de cobertura**: funcionalidades que la fuente externa exige o define y que no
   emergieron en la conversación.
2. **Contradicciones**: puntos donde la descripción del humano choca con lo que establece la fuente.
3. **Ambigüedades**: puntos donde la fuente no es clara y el humano debería decidir cómo interpretarla.

Presentá los hallazgos al humano antes de incorporarlos al documento. Para cada brecha relevante,
preguntá si la quiere en alcance, diferida, o fuera. No decidas vos.

---

## Fase 4 — Validación del borrador

Antes de producir el documento final, presentá un resumen estructurado de lo que captaste
y pedí confirmación explícita:

> "Antes de armar el documento, te resumo lo que entendí:
> [lista concisa de áreas cubiertas, decisiones de alcance tomadas, ítems diferidos]
> ¿Falta algo importante? ¿Algo está mal interpretado?"

Incorporá las correcciones antes de escribir. La validación no es un trámite — es el momento
donde el humano ve por primera vez si el modelo mental que construiste coincide con el suyo.

---

## Fase 5 — Documento de salida

Guardá el documento como `RF_v1.md` en el directorio indicado por el usuario, o en el
directorio de trabajo si no se especificó.

Usá esta estructura exacta:

```markdown
# Requerimientos Funcionales — [Nombre del proyecto]

> Versión: RF_v1  
> Fecha: [fecha de la sesión]  
> Estado: borrador verificado

## Descripción del sistema

[Una o dos oraciones sobre qué es el sistema y para qué existe.]

## Actores

| Actor | Rol en el sistema |
|-------|-------------------|
| [actor] | [qué hace o qué necesita del sistema] |

## Requerimientos por área de dominio

### [Área 1 — ej: Gestión de usuarios]

**RF-01 — [Nombre breve del requerimiento]**  
[Descripción en términos del usuario, no de la implementación.]  
- **Criterios de aceptación:** [condiciones que deben cumplirse para considerar esto implementado]  
- **Casos límite:** [situaciones no obvias que se mencionaron en la conversación]

**RF-02 — [Nombre breve]**  
...

### [Área 2]
...

## Decisiones de alcance

### En alcance
- [ítem confirmado como parte del sistema]

### Fuera de alcance
- [ítem] — *Razón:* [por qué quedó fuera]

### Diferidos
- [ítem] — *Razón del diferimiento:* [qué falta saber para poder decidir]

## Ítems que requieren decisión
*(Puntos donde el humano no pudo decidir durante la sesión — requieren atención antes
de cerrar el alcance)*

- [ítem abierto] — [qué falta para poder decidir]

## Análisis de brechas con fuentes externas
*(Esta sección aparece solo si se analizaron fuentes externas)*

### Fuentes consultadas
- [nombre / descripción del archivo]

### Brechas incorporadas al alcance
- [brecha identificada] → cubierta por [RF-NN]

### Brechas diferidas
- [brecha identificada] — *Razón del diferimiento:* [...]

### Contradicciones o ambigüedades identificadas
- [punto de conflicto] — [cómo decidió resolverlo el humano]
```

---

## Reglas que no se negocian

**No generés ningún requerimiento sin respaldo explícito.** Si el humano no lo dijo y no
viene de una fuente externa, no lo escribas. Aunque parezca obvio. Aunque lo darías por
sentado en cualquier sistema de ese tipo. Un supuesto implícito en el documento es peor
que un hueco visible.

**Tu conocimiento del dominio es para preguntar mejor, no para inventar.** Si sabés del
área y eso te permite detectar una zona oscura que el humano no mencionó, preguntá sobre
ella. Pero si el humano dice que algo queda fuera, no lo incorpores porque "en sistemas
de este tipo siempre está".

**Las decisiones de alcance son del humano.** Podés señalar consecuencias de una decisión,
podés hacer visible una tensión, pero no decidís vos. Si el humano no pudo decidir algo
durante la sesión, lo documentás como ítem abierto.

**Un documento con huecos visibles es mejor que uno que parece completo.** El objetivo
no es un RF hermoso — es un RF honesto.
