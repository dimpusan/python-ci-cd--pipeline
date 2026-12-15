
from flask import Flask, jsonify

app = Flask(__name__)

users = []


@app.route("/")
def home():
    return "Welcome to my Python DevSecOps application!"


@app.route("/health")
def health():
    return jsonify(status="healthy"), 200


@app.route("/add/<int:a>/<int:b>")
def add_numbers(a, b):
    result = a + b

    return jsonify(
        number1=a,
        number2=b,
        result=result
    ), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
