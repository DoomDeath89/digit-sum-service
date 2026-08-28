"""Tests unitarios/integración para el Digit Sum Service (Flask)."""

from main import app

app.config["TESTING"] = True
client = app.test_client()


def test_sum_digits_post_positive():
    res = client.post("/sum-digits", json={"number": 123})
    assert res.status_code == 200
    assert res.get_json() == {"number": 123, "digits": [1, 2, 3], "sum": 6}


def test_sum_digits_post_negative():
    res = client.post("/sum-digits", json={"number": -456})
    assert res.status_code == 200
    assert res.get_json() == {"number": -456, "digits": [4, 5, 6], "sum": 15}


def test_sum_digits_post_zero():
    res = client.post("/sum-digits", json={"number": 0})
    assert res.status_code == 200
    assert res.get_json() == {"number": 0, "digits": [0], "sum": 0}


def test_sum_digits_post_invalid_input():
    res = client.post("/sum-digits", json={"number": "abc"})
    assert res.status_code == 422


def test_sum_digits_post_missing_field():
    res = client.post("/sum-digits", json={})
    assert res.status_code == 422


def test_sum_digits_get():
    res = client.get("/sum-digits/123")
    assert res.status_code == 200
    assert res.get_json() == {"number": 123, "digits": [1, 2, 3], "sum": 6}


def test_health():
    res = client.get("/health")
    assert res.status_code == 200
    assert res.get_json() == {"status": "healthy"}


def test_root():
    res = client.get("/")
    assert res.status_code == 200
    assert "sumar" in res.get_json()["message"]
