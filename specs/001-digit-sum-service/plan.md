# Implementation Plan: Web Service de Suma de Dígitos

**Branch**: `001-digit-sum-service` | **Date**: 2026-08-28 | **Spec**: [spec.md](spec.md)

**Input**: Feature specification from `/specs/001-digit-sum-service/spec.md`

## Summary

Crear un web service en Python (FastAPI) que expone un endpoint HTTP. El cliente envía un
número entero y el servicio retorna la suma de sus dígitos. El servicio expone también un
endpoint de estado y documentación interactiva (OpenAPI/Swagger). Implementación stateless,
validada por Pydantic, con manejo claro de entradas inválidas.

## Technical Context

**Language/Version**: Python 3.14

**Primary Dependencies**: FastAPI, Pydantic, Uvicorn

**Storage**: N/A (stateless, sin persistencia)

**Testing**: pytest (con TestClient de FastAPI) para validar los endpoints

**Target Platform**: Windows / Linux (servidor)

**Project Type**: web-service

**Performance Goals**: respuesta < 1s (ampliamente superado por la simplicidad)

**Constraints**: stateless, determinista, manejo claro de errores

**Scale/Scope**: un solo endpoint principal + health + docs

## Constitution Check

*GATE: Debe pasar antes de la fase 0. Se re-chequea después del diseño.*

- Cumple I (Testable Web Service): cada endpoint es testable vía HTTP. ✓
- Cumple II (Simplicity First): implementación mínima, sin dependencias extra. ✓
- Cumple III (Stateless Operation): sin estado compartido. ✓
- Cumple IV (Clear Error Handling): Pydantic valida y devuelve 422 con detalle. ✓
- Cumple V (Deterministic Behavior): la suma de dígitos es pura/determinística. ✓

## Project Structure

### Documentation (this feature)

```text
specs/001-digit-sum-service/
├── plan.md              # Este archivo
├── spec.md              # Especificación de la feature
├── tasks.md             # Tareas de implementación
└── checklists/
    └── requirements.md  # Checklist de calidad de la spec
```

### Source Code (repository root)

```text
main.py                  # Aplicación FastAPI (endpoints)
requirements.txt         # Dependencias del proyecto
FLOW.md                  # Documentación del flujo del servicio
tests/
└── test_main.py         # Pruebas unitarias/integración de los endpoints
```

**Structure Decision**: Proyecto simple, todo en la raíz (`main.py`) según el principio de
simplicidad. Se añade `tests/` para validar el comportamiento.

## Building Blocks

### Endpoints

| Endpoint | Método | Input | Output |
|----------|--------|-------|--------|
| `/` | GET | - | mensaje informativo |
| `/health` | GET | - | `{"status": "healthy"}` |
| `/sum-digits` | POST | `{"number": int}` | `{number, digits, sum}` |
| `/sum-digits/{number}` | GET | int en URL | `{number, digits, sum}` |

### Lógica de suma

`sum_digits(n) -> (digits, total)`:
1. Tomar valor absoluto de `n`.
2. Convertir a string y extraer cada dígito como entero.
3. Sumar todos los dígitos.

## Complexity Tracking

> No hay violaciones de la constitution: el diseño es simple y directo.

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| Ninguna   | -          | -                                    |
