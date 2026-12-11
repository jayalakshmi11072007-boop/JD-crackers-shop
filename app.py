from flask import Flask, render_template, jsonify

app = Flask(__name__)

# Sample catalogue information. Replace with accurate, legally permitted
# business information before publishing.
products = [
    {"id": 1, "name": "Flower Pots", "category": "Ground Collection",
     "description": "Product information available on request."},
    {"id": 2, "name": "Sparklers", "category": "Light Collection",
     "description": "Product information available on request."},
    {"id": 3, "name": "Festival Gift Box", "category": "Gift Collections",
     "description": "Product information available on request."},
    {"id": 4, "name": "Celebration Collection", "category": "Gift Collections",
     "description": "Product information available on request."}
]

@app.route("/")
def home():
    return render_template("index.html", products=products)

@app.route("/products")
def get_products():
    return jsonify(products)

if __name__ == "__main__":
    # Local development only. Use a production WSGI server when deploying.
    app.run(debug=True)
