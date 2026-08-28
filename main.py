"""Web service en Flask que suma los dígitos de un número."""

from flask import Flask, jsonify, request

app = Flask(__name__)
app.config["JSON_SORT_KEYS"] = False


def sum_digits(n: int) -> tuple[list[int], int]:
    digits = [int(d) for d in str(abs(n))]
    return digits, sum(digits)


def build_response(number):
    digits, total = sum_digits(number)
    return jsonify(number=number, digits=digits, sum=total)


@app.route("/")
def root():
    return jsonify(message="Digit Sum Service - Envia un numero para sumar sus digitos")


@app.route("/health")
def health():
    return jsonify(status="healthy")


@app.route("/sum-digits", methods=["POST"])
def sum_digits_endpoint():
    data = request.get_json(silent=True)
    if not isinstance(data, dict) or "number" not in data:
        return jsonify(error="campo 'number' requerido"), 422
    number = data["number"]
    if not isinstance(number, int) or isinstance(number, bool):
        return jsonify(error="'number' debe ser un entero"), 422
    return build_response(number)


@app.route("/sum-digits/<int:number>", methods=["GET"])
def sum_digits_get(number):
    return build_response(number)


@app.errorhandler(404)
def not_found(e):
    return jsonify(error="recurso no encontrado"), 404


@app.errorhandler(422)
def unprocessable(e):
    return jsonify(error="entrada invalida"), 422


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
