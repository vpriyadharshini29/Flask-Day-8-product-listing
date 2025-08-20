from flask import Flask, render_template, jsonify, request

app = Flask(__name__)

PRODUCTS = [
    {"id": 1, "name": "Laptop Pro 14", "price": 1200},
    {"id": 2, "name": "Noise-Cancel Headphones", "price": 199},
    {"id": 3, "name": "Wireless Mouse", "price": 29},
    {"id": 4, "name": "USB-C Dock", "price": 89},
    {"id": 5, "name": "4K Monitor", "price": 349},
    {"id": 6, "name": "Mechanical Keyboard", "price": 129},
]

@app.route('/')
def index():
    return render_template('index.html', title='Product Listing')

@app.get('/api/products')
def api_products():
    q = request.args.get('q', '').lower()
    results = [p for p in PRODUCTS if q in p['name'].lower()]
    return jsonify(results)

if __name__ == '__main__':
    app.run(debug=True)
