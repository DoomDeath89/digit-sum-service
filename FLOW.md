# Flujo del Digit Sum Service

```
┌─────────────────────────────────────────────────────────────────┐
│                    DIGIT SUM SERVICE                             │
└─────────────────────────────────────────────────────────────────┘

  ┌──────────┐
  │ Cliente  │
  └────┬─────┘
       │
       │  POST /sum-digits   ──  { "number": 123 }
       │  GET  /sum-digits/123
       │
       ▼
  ┌──────────────────┐
  │   Flask App      │
  │   (main.py)      │
  └────────┬─────────┘
           │
           ▼
  ┌──────────────────┐
  │  Validar Input   │────  Invalido ────► 422 Error
  │  (manual)        │
  └────────┬─────────┘
           │ Valido
           ▼
  ┌──────────────────┐
  │ sum_digits(n)    │
  │                  │
  │ 1. abs(n)        │
  │ 2. str(abs(n))   │
  │ 3. [int(d) for d │
  │    in string]    │
  │ 4. sum(digits)   │
  └────────┬─────────┘
           │
           ▼
  ┌──────────────────┐
  │ Respuesta JSON   │
  │ {                │
  │   "number": 123, │
  │   "digits":      │
  │     [1,2,3],     │
  │   "sum": 6       │
  │ }                │
  └────────┬─────────┘
           │
           ▼
       ┌───────┐
       │Cliente│
       └───────┘


FLUJO DETALLADO:

1. RECEPCIÓN
   ─────────
   • Cliente envía número vía:
     - POST /sum-digits  (body: { "number": 123 })
     - GET  /sum-digits/123

2. VALIDACIÓN
   ──────────
   • Flask valida el campo 'number' (que exista y sea entero)
   • Si falla → Error 422 con detalle

3. PROCESAMIENTO
   ─────────────
   • Convierte a valor absoluto (soporta negativos)
   • Convierte a string para iterar dígitos
   • Extrae cada dígito como entero
   • Suma todos los dígitos

4. RESPUESTA
   ──────────
   • Retorna JSON con:
     - number: número original
     - digits: array de dígitos
     - sum: suma total


EJEMPLOS:

  Request:  { "number": 123 }
  Response: { "number": 123, "digits": [1, 2, 3], "sum": 6 }

  Request:  { "number": -456 }
  Response: { "number": -456, "digits": [4, 5, 6], "sum": 15 }

  Request:  { "number": 1001 }
  Response: { "number": 1001, "digits": [1, 0, 0, 1], "sum": 2 }
```
