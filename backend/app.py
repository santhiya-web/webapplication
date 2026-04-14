from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# Sample products
products = [
    {"name": "Laptop", "price": 20000},
    {"name": "Mouse", "price": 500}
]

# Store added products
added_products = []

@app.route('/products')
def get_products():
    return jsonify(products)

@app.route('/add-product', methods=['POST'])
def add_product():
    data = request.get_json()
    name = data['name']
    price = data['price']

    added_products.append({"name": name, "price": price})

    return jsonify({"message": f"Added: {name} (₹{price})"})

@app.route('/')
def home():
    return "Smart Backend Running!"

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000)
