"""Web service que suma los dígitos de un número."""

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(
    title="Digit Sum Service",
    description="Servicio web que recibe un número y retorna la suma de sus dígitos",
    version="1.0.0",
)


class NumberRequest(BaseModel):
    number: int


class DigitSumResponse(BaseModel):
    number: int
    digits: list[int]
    sum: int


def sum_digits(n: int) -> tuple[list[int], int]:
    digits = [int(d) for d in str(abs(n))]
    return digits, sum(digits)


@app.get("/")
def root():
    return {"message": "Digit Sum Service - Envia un número para sumar sus dígitos"}


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/sum-digits", response_model=DigitSumResponse)
def sum_digits_endpoint(req: NumberRequest):
    digits, total = sum_digits(req.number)
    return DigitSumResponse(
        number=req.number,
        digits=digits,
        sum=total,
    )


@app.get("/sum-digits/{number}", response_model=DigitSumResponse)
def sum_digits_get(number: int):
    digits, total = sum_digits(number)
    return DigitSumResponse(
        number=number,
        digits=digits,
        sum=total,
    )
