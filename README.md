# Digit Sum Service

Web service en **Python (Flask)** que recibe un número entero y retorna la **suma de sus
dígitos**. Desarrollado con **Spec-Driven Development (SDD)** vía [GitHub Spec Kit](https://github.github.com/spec-kit/)
y versionado con **GitFlow**.

## Características

- Recibe un número entero y calcula la suma de sus dígitos.
- Soporta números positivos, negativos (ignora el signo) y el cero.
- Rango válido de entrada: `-10^18` a `10^18` (protege contra números desmedidos).
- Manejo claro de entradas inválidas (error `422`).
- Endpoints de estado (`/health`) y raíz informativa (`/`).
- Cobertura de tests con `pytest` (8 tests).
- Sin estado (stateless), determinista y simple (según la constitution del proyecto).

## Endpoints

| Método | Ruta                 | Input                | Output                                        |
|--------|----------------------|----------------------|-----------------------------------------------|
| GET    | `/`                  | -                    | Mensaje informativo                           |
| GET    | `/health`            | -                    | `{"status": "healthy"}`                       |
| POST   | `/sum-digits`        | `{"number": int}`    | `{"number", "digits": [...], "sum": n}`       |
| GET    | `/sum-digits/{num}`  | int en la URL        | `{"number", "digits": [...], "sum": n}`       |

### Ejemplo

```bash
curl -X POST http://localhost:8000/sum-digits \
  -H "Content-Type: application/json" \
  -d '{"number": 123}'
```

```json
{ "number": 123, "digits": [1, 2, 3], "sum": 6 }
```

## Requisitos

- Python 3.x
- Flask (ver `requirements.txt`)

## Instalación y ejecución

```bash
pip install -r requirements.txt
python main.py            # servidor en http://localhost:8000
```

> Nota: en producción usa un servidor WSGI (gunicorn, waitress), no el servidor de
> desarrollo de Flask.

## Despliegue en Render

1. Crea un **Web Service** (no "Static Site") vinculado a este repositorio.
2. **Runtime**: Python.
3. **Build Command**: `pip install -r requirements.txt`
4. **Start Command**: `gunicorn main:app` (definido también en el `Procfile`).

El `Procfile` y `gunicorn` ya están incluidos; Render los detecta automáticamente.

> El error `StaticPublishPath must be a relative path` ocurre al crear un **Static Site**
> por error. Para este proyecto usa siempre **Web Service**.

## Tests

```bash
pytest tests/ -v
```

## Estructura

```
.
├── main.py                  # Aplicación Flask
├── tests/test_main.py       # Tests unitarios/integración
├── specs/001-digit-sum-service/   # Artefactos SDD (spec, plan, tasks)
├── .specify/                # Configuración y plantillas Spec Kit
├── .opencode/               # Comandos /speckit.* y skills
├── README.md
├── CHANGELOG.md
└── FLOW.md
```

## Convenciones del proyecto

Este repositorio usa un flujo de trabajo estandarizado:

- **Spec-Driven Development (SDD)** con [Spec Kit](https://github.github.com/spec-kit/):
  `Spec → Plan → Tasks → Implement`.
- **GitFlow**: ramas `main` (producción) y `develop` (desarrollo), feature/release/hotfix
  branches, semver y tags por release.
- **Code review**: revisión de seguridad según OWASP, principios **SOLID**, buenas
  prácticas y patrones de diseño.
- La skill `dev-workflow` de opencode codifica estas reglas.

## Licencia

Proyecto de uso personal/educativo.
