# Changelog

Todos los cambios notables de este proyecto se registran en este archivo.

El formato se basa en [Keep a Changelog](https://keepachangelog.com/es/1.1.0/), y el
versionado sigue [Semantic Versioning](https://semver.org/lang/es/).

## [1.4.0] - 2026-08-28

### Added

- `gunicorn` como servidor WSGI de producción en `requirements.txt`.
- `Procfile` para despliegue automático en Render.
- Sección de despliegue en `README.md` (Web Service, build/start commands).

## [1.3.0] - 2026-08-28

### Added

- Límite de rango de entrada `-10^18` a `10^18` para proteger contra consumo excesivo
  de recursos con números desmedidos (OWASP A04).
- Función pura `validate_number` que centraliza la validación de tipo y rango (SOLID-S,
  DRY, testeable), aplicada a endpoints POST y GET.
- Tests de seguridad y validación de rango (límites superior e inferior).

### Changed

- Type hints consistentes en `main.py`.
- Documentado el rango válido en `README.md`.

### Removed

- Error handler `422` sin uso (código muerto, YAGNI).

## [1.2.0] - 2026-08-28

### Added

- `README.md` con documentación del proyecto, endpoints, uso y convenciones.
- `CHANGELOG.md` siguiendo el formato Keep a Changelog.
- Skill de opencode `dev-workflow` que codifica el flujo estándar: SDD (Spec Kit),
  GitFlow, code review con seguridad OWASP, principios SOLID, buenas prácticas y
  patrones de diseño.
- `opencode.json` registrando la ruta de skills del proyecto.

## [1.1.0] - 2026-08-28

### Cambiado

- Migración del framework de **FastAPI/Pydantic/Uvicorn** a **Flask** (app `main.py`).
- Validación del request ahora es manual y devuelve `422` para entradas inválidas.
- Tests reescritos con `test_client` de Flask (8 tests).
- Actualizados spec, plan, tasks, constitution y FLOW.md a Flask.
- Eliminadas referencias a Swagger/`/docs` (no disponible en Flask).

### Added

- Nuevo test de campo `number` ausente devuelve `422`.

## [1.0.0] - 2026-08-28

### Added

- Web service en **FastAPI** para sumar los dígitos de un número.
- Endpoints `POST /sum-digits`, `GET /sum-digits/{number}`, `GET /health` y `GET /`.
- Inicialización del flujo **SDD** con GitHub Spec Kit (constitution, spec, plan, tasks).
- Configuración **GitFlow** (`main` + `develop`) y modelo de releases semver.
- Tests unitarios/integración con `pytest` (7 tests).
- Documentación de flujo (`FLOW.md`).
