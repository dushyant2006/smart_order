from flask import Flask, jsonify, request, render_template
from orders import OrderService
from utils import encode_order_name

app = Flask(__name__)
service = OrderService()

@app.route("/")
def home():
    return render_template(
        "orders.html",
        orders=service.get_orders()
    )

@app.route("/api/orders", methods=["GET"])
def get_orders():
    return jsonify(service.get_orders())

@app.route("/api/orders", methods=["POST"])
def create_order():
    data = request.get_json()

    order = service.create_order(
        data["product"],
        data["quantity"]
    )

    return jsonify(order), 201

@app.route("/api/encode/<name>")
def encode_name(name):
    return jsonify({
        "encoded": encode_order_name(name)
    })

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
