
from flask import Flask, render_template, request, redirect, url_for
from database import get_db_connection
app = Flask(__name__)
@app.route("/")

@app.route("/")
def home():

    connection = get_db_connection()

    products = connection.execute(
        "SELECT * FROM products"
    ).fetchall()

    connection.close()

    total_products = len(products)

    total_stock = sum(
        product["quantity"] for product in products
    )

    inventory_value = sum(
        product["quantity"] * product["price"]
        for product in products
    )
 
    low_stock_count = sum(
        1 for product in products
        if product["quantity"] <= 10
    )

# Smart Reorder Estimator

    target_stock = 20

    reorder_products = []

    for product in products:

        if product["quantity"] <= 10:

            reorder_quantity = target_stock - product["quantity"]

            reorder_products.append({
                "id": product["id"],
                "item_name": product["item_name"],
                "quantity": product["quantity"],
                "reorder_quantity": reorder_quantity
            })


    return render_template(
        "index.html",
        products=products,
        total_products=total_products,
        total_stock=total_stock,
        inventory_value=inventory_value,
        low_stock_count=low_stock_count,
        reorder_products=reorder_products
    )

@app.route("/add", methods=["POST"])

def add_product():
    item_name = request.form["item_name"].strip()
    category = request.form["category"].strip()
    quantity = request.form["quantity"]
    price = request.form["price"]
    if not item_name or not category:
        return "Product name and category are required.", 400

    try:
        quantity = int(quantity)
        price = float(price)

        if quantity < 0 or price < 0:
            return "Quantity and price cannot be negative.", 400

    except ValueError:
        return "Enter valid quantity and price.", 400
    connection = get_db_connection()
    connection.execute("""
        INSERT INTO products (item_name, category, quantity, price)
        VALUES (?, ?, ?, ?)
    """, (item_name, category, quantity, price))

    connection.commit()
    connection.close()
    return redirect(url_for("home"))

@app.route("/update/<int:product_id>", methods=["POST"])
def update_product(product_id):

    quantity = request.form["quantity"]

    try:
        quantity = int(quantity)

        if quantity < 0:
            return "Quantity cannot be negative.", 400

    except ValueError:
        return "Enter a valid quantity.", 400

    connection = get_db_connection()

    connection.execute("""
        UPDATE products
        SET quantity = ?
        WHERE id = ?
    """, (quantity, product_id))

    connection.commit()
    connection.close()

    return redirect(url_for("home"))
@app.route("/delete/<int:product_id>", methods=["POST"])
def delete_product(product_id):

    connection = get_db_connection()

    connection.execute("""
        DELETE FROM products
        WHERE id = ?
    """, (product_id,))

    connection.commit()
    connection.close()

    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)
