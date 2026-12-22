
from flask import Flask, jsonify, request

app = Flask(__name__)

orders = [
    {
        "id": 1,
        "customer": "Rahul",
        "food": "Pizza",
        "price": 250,
        "status": "Pending"
    },
    {
        "id": 2,
        "customer": "Amit",
        "food": "Burger",
        "price": 150,
        "status": "Delivered"
    }
]

# Home API
@app.route("/")
def home():
    return jsonify({"message": "Welcome to Food Delivery Tracker API"})

# Get all orders
@app.route("/orders", methods=["GET"])
def get_orders():
    return jsonify(orders)

# Add new order
@app.route("/orders", methods=["POST"])
def add_order():
    data = request.get_json()

    new_order = {
        "id": max([o["id"] for o in orders], default=0) + 1,
        "customer": data["customer"],
        "food": data["food"],
        "price": data["price"],
        "status": "Pending"
    }

    orders.append(new_order)

    return jsonify({
        "message": "Order added successfully",
        "order": new_order
    }), 201

# Update order
@app.route("/orders/<int:order_id>", methods=["PUT"])
def update_order(order_id):
    for order in orders:
        if order["id"] == order_id:
            data = request.get_json()
            order["status"] = data["status"]

            return jsonify({
                "message": "Order updated successfully",
                "order": order
            })

    return jsonify({"error": "Order not found"}), 404

# Delete order
@app.route("/orders/<int:order_id>", methods=["DELETE"])
def delete_order(order_id):
    for order in orders:
        if order["id"] == order_id:
            orders.remove(order)
            return jsonify({"message": "Order deleted successfully"})

    return jsonify({"error": "Order not found"}), 404


if __name__ == "__main__":
    app.run(debug=True)
