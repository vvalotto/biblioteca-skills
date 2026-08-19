# Plantilla — CHECKLIST-INSTALACION_v1.md

Deriva directamente de las decisiones de PLAN_CM_v1.md — no reabrir preguntas de
calibración acá, solo traducir el stack ya decidido en pasos concretos de instalación.
Omitir cualquier bloque que no aplique (ej. sin frontend, sin infraestructura
desplegable) en vez de dejarlo vacío con placeholders.

```markdown
# Checklist de Instalación — <Nombre del proyecto>

> Estado documental: operativo
> Uso principal: guía de arranque del entorno de desarrollo antes de iniciar <primera unidad de trabajo>
> Fuente normativa relacionada: `PLAN_CM_v1.md`
> Última actualización: <AAAA-MM-DD>

---

## 1. Propósito

Checklist de herramientas y artefactos que deben instalarse/configurarse antes de
arrancar <primera unidad de trabajo, ej. "el primer incremento" o "el primer sprint">.
Marcar cada ítem al completarlo. No se avanza con ítems obligatorios sin marcar.

---

## 2. Runtime y gestores

- [ ] <lenguaje y versión mínima>
- [ ] <gestor de paquetes / entorno virtual>
- [ ] <runtime de frontend, si aplica>
- [ ] <CLI de gestión de trabajo externo, si aplica — GitHub CLI, Jira CLI, etc.>

---

## 3. Herramientas de calidad (según §10 de PLAN_CM_v1.md)

- [ ] <linter / formateador>
- [ ] <analizador estático>
- [ ] <framework de tests>
- [ ] Configurar umbrales/reglas específicas del proyecto (no dejar los defaults
      genéricos de la herramienta si el proyecto tiene un estilo arquitectónico propio
      — ver §3 de PLAN_CM_v1.md)
- [ ] Hook de pre-commit / pre-push, si el gate de §10 lo requiere
- [ ] Activar el hook explícitamente si el gestor de hooks no se activa solo al clonar

---

## 4. Frontend **[CONDICIONAL — solo si el proyecto tiene UI]**

- [ ] Instalar dependencias de frontend
- [ ] Configurar linter de frontend
- [ ] Confirmar que `docs/design/ux/` (o carpeta equivalente) existe si el gate UX de
      §5 de PLAN_CM_v1.md está activo

---

## 5. CI/CD **[CONDICIONAL — solo si hay infraestructura desplegable]**

- [ ] Crear workflow de CI para push/PR a la rama de integración: lint + tests
- [ ] Crear workflow (o job condicional) para build + deploy en merge/tag a la rama
      principal
- [ ] Crear archivo de empaquetado (Dockerfile u otro), según convención de §11 de
      PLAN_CM_v1.md
- [ ] Confirmar despliegue automático a la infraestructura elegida
- [ ] Configurar migraciones de base de datos como paso del pipeline de deploy, no del
      build de la imagen (si aplica)

---

## 6. Gestión de trabajo externa (según calibración #7)

- [ ] Confirmar que el sistema de gestión de trabajo (GitHub Issues, Jira, otro) está
      configurado y accesible
- [ ] Crear la primera unidad de agrupación (Milestone, Epic, u otra) para la primera
      unidad de trabajo
- [ ] Definir labels/etiquetas base
- [ ] Confirmar branch de integración creado desde la rama principal, si el proyecto
      usa ese modelo de branching

---

## 7. Verificación final antes de arrancar

- [ ] El framework de tests corre sin errores (aunque no haya tests aún)
- [ ] Cada herramienta de calidad corre sin errores de configuración
- [ ] Si hay hook de pre-push: push de prueba confirma que se activa
- [ ] El CLI de gestión de trabajo responde correctamente contra el repositorio real
```
