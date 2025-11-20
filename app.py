from flask import Flask, request, jsonify
from flask_cors import CORS

# Use double underscores here: __name__
app = Flask(__name__) 
CORS(app)

orders = []

@app.route("/")
def home():
    return jsonify({"message": "Backend Working!"})

@app.route("/orders", methods=["POST"])
def add_order():
    data = request.get_json()
    orders.append(data)
    return jsonify({"message": "Order Received", "order": data})

@app.route("/orders", methods=["GET"])
def get_orders():
    return jsonify({"orders": orders})

# Use double underscores here too: __name__ and "__main__"
if __name__ == "__main__":
    app.run(debug=True)

