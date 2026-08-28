"""Tests unitarios/integración para el Digit Sum Service (Flask)."""

import pytest

from main import MAX_NUMBER, MIN_NUMBER, app, validate_number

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


def test_sum_digits_post_too_large():
    res = client.post("/sum-digits", json={"number": MAX_NUMBER + 1})
    assert res.status_code == 422


def test_sum_digits_post_too_small():
    res = client.post("/sum-digits", json={"number": MIN_NUMBER - 1})
    assert res.status_code == 422


@pytest.mark.parametrize("value", [1, 0, -7])
def test_validate_number_accepts_ints_in_range(value):
    assert validate_number(value) is True


@pytest.mark.parametrize("value", ["abc", 1.5, None, True, [], MAX_NUMBER + 1, MIN_NUMBER - 1])
def test_validate_number_rejects_invalid_input(value):
    assert validate_number(value) is False
