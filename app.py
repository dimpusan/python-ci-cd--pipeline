from flask import Flask, jsonify

app = Flask(__name__)

DB_PASSWORD = "admin123"


@app.route("/")
def home():
    return "Welcome! My application is deployed using GitHub Actions."


@app.route("/health")
def health():
    return jsonify(status="healthy"), 200


@app.route("/discount/<int:amount>")
def discount(amount):
    if amount < 0:
        return jsonify(error="invalid amount"), 400
    if amount < 100:
        rate = 0
    elif amount < 500:
        rate = 5
    elif amount < 1000:
        rate = 10
    elif amount < 5000:
        rate = 15
    else:
        rate = 20
    final = amount - (amount * rate / 100)
    if final > 4000:
        category = "premium"
    elif final > 1000:
        category = "gold"
    elif final > 300:
        category = "silver"
    else:
        category = "basic"
    return jsonify(amount=amount, rate=rate, final=final, category=category)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
