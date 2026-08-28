# Tasks: Web Service de Suma de Dígitos

**Input**: Design documents from `/specs/001-digit-sum-service/`

**Prerequisites**: plan.md (required), spec.md (required)

**Tests**: Se incluyen pruebas unitarias/integración (requeridas por el spec, SC-002/SC-003).

**Organization**: Tasks agrupadas por user story para implementación y testeo
independiente de cada historia.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Puede correr en paralelo (archivos distintos, sin dependencias)
- **[Story]**: A qué user story pertenece (US1, US2, etc.)
- Se incluyen rutas de archivos exactas

## Phase 1: Setup (Infraestructura Compartida)

**Purpose**: Inicialización del proyecto y estructura básica

- [x] T001 Crear estructura de proyecto: `main.py`, `requirements.txt`
- [x] T002 Instalar dependencias: Flask en `requirements.txt`
- [x] T003 [P] Crear `tests/test_main.py` con pytest configurado

---

## Phase 2: Foundational (Prerrequisitos Bloqueantes)

**Purpose**: Infraestructura core que DEBE estar completa antes de implementar
cualquier user story

- [x] T004 Crear Flask app base en `main.py` con rutas de los endpoints
- [x] T005 [P] Definir modelos de respuesta (jsonify) para `NumberRequest`/response
- [x] T006 [P] Definir función pura `sum_digits(n)` en `main.py`

**Checkpoint**: Foundation lista - la implementación de user stories puede comenzar

---

## Phase 3: User Story 1 - Sumar dígitos de un número (Priority: P1) 🎯 MVP

**Goal**: El usuario envía un número y recibe la suma de sus dígitos

**Independent Test**: Enviar un número al endpoint y verificar la suma retornada

### Tests for User Story 1 ⚠️

> **NOTA**: Escribir estos tests ANTES, asegurar que FALLAN antes de implementar

- [x] T010 [P] [US1] Test del endpoint POST `/sum-digits` con número 123 en
  tests/test_main.py
- [x] T011 [P] [US1] Test del endpoint POST `/sum-digits` con número negativo -456 en
  tests/test_main.py
- [x] T012 [P] [US1] Test del endpoint POST con número 0 en tests/test_main.py
- [x] T013 [P] [US1] Test de entrada no numérica devuelve error 422 en tests/test_main.py
- [x] T014 [P] [US1] Test del endpoint GET `/sum-digits/{number}` en tests/test_main.py

### Implementation for User Story 1

- [x] T015 [US1] Implementar endpoint POST `/sum-digits` en `main.py`
- [x] T016 [US1] Implementar endpoint GET `/sum-digits/{number}` en `main.py`
- [x] T017 [US1] Añadir validación y manejo de errores (422 si entrada no válida)

**Checkpoint**: User Story 1 completa y testeable de forma independiente

---

## Phase 4: User Story 2 - Documentación y estado (Priority: P2)

**Goal**: El desarrollador puede consultar la documentación interactiva y el estado del
servicio

**Independent Test**: Acceder a `/health` y la raíz `/`

### Tests for User Story 2 ⚠️

- [x] T018 [P] [US2] Test del endpoint GET `/health` devuelve healthy en
  tests/test_main.py
- [x] T019 [P] [US2] Test de la raíz `/` devuelve mensaje informativo en
  tests/test_main.py

### Implementation for User Story 2

- [x] T020 [US2] Implementar endpoint GET `/health` en `main.py`
- [x] T021 [US2] Implementar endpoint GET `/` en `main.py`

**Checkpoint**: User Stories 1 y 2 funcionales de forma independiente

---

## Phase 5: Polish & Cross-Cutting Concerns

**Purpose**: Mejoras que afectan a múltiples user stories

- [x] T022 Crear `tests/test_main.py` ejecutando `pytest` y validando resultado
- [x] T023 Documentar el flujo en `FLOW.md`
- [x] T024 Ejecutar validación final completa

---

## Feature 004 - Security Hardening (OWASP)

**Purpose**: Endurecer el servicio frente a OWASP A04 (insecure design / DoS) y mejorar la
calidad del código (SOLID, DRY, YAGNI).

- [x] T025 Extraer función pura `validate_number` para validación de rango/tipo
  (SOLID-S, DRY, testeable) en `main.py`
- [x] T026 Definir límites `MIN_NUMBER`/`MAX_NUMBER` (±10^18) para evitar consumo
  excesivo de CPU/memoria con números desmedidos (OWASP A04)
- [x] T027 Aplicar `validate_number` en endpoints POST y GET `/sum-digits`
- [x] T028 Añadir type hints consistentes en `main.py`
- [x] T029 Eliminar error handler 422 muerto (YAGNI)
- [x] T030 Añadir tests de rango límite y validación (tests/test_main.py)
- [x] T031 Documentar el rango válido en README.md

---

## Feature 005 - Despliegue en Render

**Purpose**: Habilitar el despliegue del web service en Render como **Web Service**
(no estático) con WSGI.

- [x] T032 Añadir `gunicorn>=21.0.0` a `requirements.txt`
- [x] T033 Crear `Procfile` con `web: gunicorn main:app`
- [x] T034 Documentar comandos de build/start de Render en `README.md`
- [x] T035 Actualizar `CHANGELOG.md` (v1.4.0)

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: Sin dependencias - puede comenzar inmediatamente
- **Foundational (Phase 2)**: Depende de Setup - BLOQUEA todas las user stories
- **User Stories (Phase 3+)**: Dependen de la fase Foundational
- **Polish (Final)**: Depende de que las user stories estén completas

### User Story Dependencies

- **User Story 1 (P1)**: Puede comenzar tras Foundational, sin dependencias de otras
  historias
- **User Story 2 (P2)**: Puede comenzar tras Foundational, independiente de US1

### Within Each User Story

- Tests DEBEN escribirse y FALLAR antes de implementar
- Función pura antes de endpoints
- Story completa antes de pasar a la siguiente

### Parallel Opportunities

- Tasks de Setup marcadas [P] en paralelo
- Tests de una user story marcados [P] pueden correr en paralelo

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Completar Phase 1: Setup
2. Completar Phase 2: Foundational (CRÍTICO - bloquea todo)
3. Completar Phase 3: User Story 1 (MṼP)
4. **PARAR y VALIDAR**: Testear US1 de forma independiente

### Incremental Delivery

1. Setup + Foundational → Fundación lista
2. Añadir User Story 1 → Testear independientemente (MVP!)
3. Añadir User Story 2 → Testear independientemente

---

## Notes

- [P] tasks = archivos distintos, sin dependencias
- [Story] etiqueta la task a una user story específica
- Cada user story debe ser completable y testeable independientemente
- Verificar que los tests fallen antes de implementar
- Commit después de cada task o grupo lógico
