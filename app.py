from flask import Flask, render_template
import requests
app= Flask(__name__)

@app.route("/")
def product_list():
    response= requests.get("https://fakestoreapi.com/products")
    products = response.json()
    return render_template("products.html",products=products)

@app.route("/product/<int:product_id>")
def product_detail(product_id):
    response= requests.get(f"https://fakestoreapi.com/products/{product_id}")
    product=response.json()
    return render_template("details.html",product=product)
    
if __name__== "__main__":
    app.run(debug=True)    
 


