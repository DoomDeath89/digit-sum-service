---
name: dev-workflow
description: Flujo de trabajo de desarrollo estándar del proyecto. Usar SIEMPRE al iniciar, continuar, modificar, revisar o desplegar cualquier feature, cambio de código, bug, refactor, o tarea de desarrollo en este respo. Cubre Spec-Driven Development (SDD/Spec Kit), GitFlow, code review con seguridad OWASP, principios SOLID, buenas prácticas y patrones de diseño. Actívala al empezar cualquier tarea de desarrollo y ante palabras como speckit, sdd, gitflow, codereview, owasp, solid, patrones, buenas practicas, implementar, feature, hotfix, release, refactor.
---

# Dev Workflow — Flujo de Desarrollo Estándar

Esta skill codifica el flujo de trabajo NO NEGOCIABLE de este proyecto. Toda tarea de
desarrollo DEBE seguirlo. No empieces a escribir código hasta haber completado las fases
de especificación y planificación pertinentes.

## Pila de herramientas del proyecto

- **Python** + **Flask** (framework web).
- **SDD / Spec Kit** (`.specify/`, comandos `/speckit.*` en `.opencode/commands/`).
- **GitFlow** (ramas `main`, `develop`, `feature/*`, `release/*`, `hotfix/*`).
- **pytest** para tests.
- Semver + tags por release.

## Regla de oro

> **Primero el SPEC, luego el PLAN, luego las TASKS, después el CÓDIGO.**
> Nunca saltes a implementar sin entender el "qué" (spec) y el "cómo" (plan).
> Aplica esta regla proporcionalmente: un fix pequeño requiere menos pasos formales que
> una feature nueva, pero SIEMPRE se pasa por spec → plan → tasks → implement.

---

## 1. Spec-Driven Development (SDD) con Spec Kit

Sigue la cadena de comandos `/speckit.*` en este orden:

1. **`/speckit.constitution`** — (solo la primera vez o al cambiar principios) establece
   las reglas y principios del proyecto en `.specify/memory/constitution.md`.
2. **`/speckit.specify`** — crea la especificación de la feature en
   `specs/<NNN>-<nombre>/spec.md`. Define USUARIO qué necesita y POR QUÉ, sin detalles de
   implementación. Prioriza user stories (P1, P2, P3...) de forma que cada una sea
   independientemente testeable (MVP primero).
3. **`/speckit.clarify`** *(opcional)* — resuelve ambigüedades de la spec.
4. **`/speckit.plan`** — genera el plan técnico en `specs/<NNN>-<nombre>/plan.md`:
   stack, estructura, dependencias, enfoque. Hace el Constitution Check.
5. **`/speckit.checklist`** *(opcional)* — checklist de calidad de la spec.
6. **`/speckit.tasks`** — genera `tasks.md` con tareas accionables, agrupadas por user
   story, con rutas de archivos exactas. Los tests se escriben PRIMERO y deben FALLAR
   antes de implementar.
7. **`/speckit.analyze`** *(opcional)* — chequeo de consistencia entre artefactos.
8. **`/speckit.implement`** — ejecuta la implementación siguiendo tasks.md.
9. **`/speckit.converge`** — evalúa el código contra la spec y añade tareas pendientes.

### Reglas SDD

- La spec NO debe contener detalles de implementación (framework, librerías, DB).
- Cada user story debe ser **independientemente testeable** y entregable.
- Los **tests se escriben antes** del código y deben fallar inicialmente (red-green).
- Criterios de éxito medibles y agnósticos a la tecnología.
- Registrar la feature directory en `.specify/feature.json`.

---

## 2. GitFlow

Modelo de ramas y versionado. Configuración prefijada en este repo.

### Ramas

| Rama              | Propósito                          | Nunca commitear directamente |
|-------------------|------------------------------------|------------------------------|
| `main`            | Producción, código estable + tag   | Sí (solo vía release/hotfix) |
| `develop`         | Integración del trabajo en curso   | Sí (solo vía feature/PR)     |
| `feature/<n>-*`   | Desarrollo de features (desde develop) | -                         |
| `release/<semver>`| Preparación de release a producción | -                            |
| `hotfix/<semver>` | Fixes urgentes en producción (desde main) | -                     |

### Flujo de trabajo

```text
feature -> develop -> release -> main (tag)
hotfix (desde main) -> main + develop
```

1. `feature` se crea **desde `develop`** (`git flow feature start <nombre>`).
2. El trabajo se hace en la feature branch, con commits atómicos y mensajes claros.
3. Tests pasan → merge a `develop` (`git flow feature finish`).
4. Para publicar: `release/<semver>` desde `develop` → merge a `main` → **tag semver** →
   merge de vuelta a `develop`.
5. Un bug en producción: `hotfix/<semver>` **desde `main`** → merge a `main` + `develop`.

### Reglas GitFlow

- Los mensajes de commit usan conventional commits: `feat:`, `fix:`, `refactor:`,
  `docs:`, `test:`, `chore:`, `style:`, `perf:`, `build:`, `ci:`.
- Versionado **semver** MAJOR.MINOR.PATCH:
  - MAJOR: cambios incompatibles.
  - MINOR: nuevas funcionalidades.
  - PATCH: fixes compatibles.
- Cada release se marca con un tag `v<semver>` anotado.
- `main` es la rama por defecto y la de producción. `develop` es la de integración.
- Borrar feature/release/hotfix branches tras integrarlas.
- Actualizar `CHANGELOG.md` con cada release (Keep a Changelog).

---

## 3. Code Review (incluye seguridad OWASP)

Antes de dar por terminada cualquier feature, realiza una revisión de código completo.
Esto aplica tanto al código que generes como a cambios de otros.

### 3.1 Seguridad OWASP Top 10 (checklist)

Revisa cada item contra el código (especialmente endpoints, entrada de usuario, salida):

1. **A01 - Broken Access Control**: ¿se controla el acceso a cada recurso/endpoint?
2. **A02 - Cryptographic Failures**: ¿hay datos sensibles en claro? ¿se usa cripto correcta?
3. **A03 - Injection**: SQL, NoSQL, OS command, XSS, LDAP... **SIEMPRE** parámetros
   preparados/librerías ORM, NUNCA concatenar input. **Escape y valida todo input.**
4. **A04 - Insecure Design**: ¿patrones de diseño inseguros o falta de límites/
   rate-limiting?
5. **A05 - Security Misconfiguration**: ¿headers de seguridad, manejo de errores que
   filtra detalles (stack traces) al cliente, config por defecto?
6. **A06 - Vulnerable Components**: ¿dependencias desactualizadas o conocidas-vulnerables?
7. **A07 - AuthN/AuthZ failures**: ¿identidad y sesiones manejadas con seguridad?
8. **A08 - Software and Data Integrity**: ¿integridad del software (CI, firmas) y datos?
9. **A09 - Logging & Monitoring failures**: ¿eventos de seguridad logueados sin
   filtrar datos sensibles?
10. **A10 - SSRF**: ¿se validan URLs/redirecciones del servidor?

**Reglas de seguridad concretas para APIs web**:

- Nunca exponer secretos/API keys/tokens en código o logs.
- Validar y sanitizar TODO el input del usuario (tipo, rango, formato, whitelist).
- No revelar stack traces ni detalles internos en respuestas de error a clientes.
- Definir headers de seguridad (Content-Type, etc.) y manejo correcto de errores.
- Respetar el principio de mínimo privilegio.
- No confiar en input del cliente sin validar.

### 3.2 Principios SOLID

Revisa que el código cumpla:

- **S** - Single Responsibility: cada clase/función tiene una única razón de cambio.
- **O** - Open/Closed: abierto a extensión, cerrado a modificación.
- **L** - Liskov Substitution: subtipos reemplazan a sus bases sin romper.
- **I** - Interface Segregation: interfaces pequeñas y específicas.
- **D** - Dependency Inversion: depender de abstracciones, no de concretas.

### 3.3 Buenas prácticas y patrones

- **DRY** (Don't Repeat Yourself) y **YAGNI** (You Aren't Gonna Need It).
- **KISS** (Keep It Simple) — simplicidad sobre complejidad innecesaria.
- **Patrones de diseño** apropiados (Factory, Strategy, Observer, Repository, etc.) solo
  cuando aportan, no por dogma.
- Nombres descriptivos y legibles; código auto-documentado.
- Funciones puras y deterministas donde sea posible (facilita testeo).
- Manejo de errores explícito y predecible.

---

## 4. Código de este proyecto (Python/Flask)

### Buenas prácticas específicas

- **Stateless**: no guardar estado mutable entre requests; funciones puras.
- **Validación de input** en cada endpoint (existencia, tipo, formato) con respuesta
  de error clara (usa código `422` para entrada inválida).
- **Tests** con pytest usando `app.test_client()`. Escribir tests antes del código.
- Lógica de negocio separada de la capa HTTP (función pura `sum_digits`, etc.).
- Mantener dependencias mínimas y documentadas en `requirements.txt`.
- Usar un WSGI server (gunicorn/waitress) en producción, no el servidor de desarrollo.

### Gestionar errores en Flask

- Devuelve `jsonify(error=...)` con el código HTTP apropiado.
- Registra errores 404/422 con `@app.errorhandler`.
- No filtres internals al cliente.

---

## 5. Estado de cada fase

Antes de completar una tarea confirma:

- [ ] Spec creada/actualizada (si aplica).
- [ ] Plan alineado con la spec.
- [ ] Tests escritos y pasando (o fallando red → green).
- [ ] Código cumple SOLID + buenas prácticas + patrón del proyecto.
- [ ] Revisión de seguridad OWASP hecha y sin hallazgos críticos.
- [ ] CHANGELOG.md actualizado.
- [ ] Feature integrada vía GitFlow y tags/versionado correctos.
- [ ] Código subido/pusheado a `develop` y `main` según corresponda.

## Recordatorio

> Tras cualquier cambio en config/skill/comando de opencode, reinicia opencode para que
> se recarguen. La configuración se lee al arrancar y no es hot-reload.
