"""Tests unitarios/integración para el Digit Sum Service."""

from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_sum_digits_post_positive():
    res = client.post("/sum-digits", json={"number": 123})
    assert res.status_code == 200
    assert res.json() == {"number": 123, "digits": [1, 2, 3], "sum": 6}


def test_sum_digits_post_negative():
    res = client.post("/sum-digits", json={"number": -456})
    assert res.status_code == 200
    assert res.json() == {"number": -456, "digits": [4, 5, 6], "sum": 15}


def test_sum_digits_post_zero():
    res = client.post("/sum-digits", json={"number": 0})
    assert res.status_code == 200
    assert res.json() == {"number": 0, "digits": [0], "sum": 0}


def test_sum_digits_post_invalid_input():
    res = client.post("/sum-digits", json={"number": "abc"})
    assert res.status_code == 422


def test_sum_digits_get():
    res = client.get("/sum-digits/123")
    assert res.status_code == 200
    assert res.json() == {"number": 123, "digits": [1, 2, 3], "sum": 6}


def test_health():
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json() == {"status": "healthy"}


def test_root():
    res = client.get("/")
    assert res.status_code == 200
    assert "sumar" in res.json()["message"]
