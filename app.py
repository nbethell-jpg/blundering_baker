from flask import Flask, render_template, request, redirect, url_for, flash
from database import(get_ingredients,
                     get_products,
                     add_product,
                     get_suppliers,
                     add_supplier,
                     get_supplier_edit)

app = Flask(__name__)
app.secret_key = "your-secret-key"

@app.route("/")
def home():
    bakery_name = "Blundering Baker"

    return render_template(
        "index.html",
        name= bakery_name,
        ingredients = [
            "Plain Flour",
            "Caster Sugar",
            "Butter",
            "Eggs"]
        )
      

@app.route("/about")
def about():
    return render_template(
        "about.html"
    )

@app.route("/products")
def products():
    products = get_products()
    return render_template(
        "products.html",
        product = products
    )

@app.route("/ingredients")
def ingredients():
    ingredient_list = get_ingredients()

    return render_template(
        "ingredients.html",
        ingredients = ingredient_list
    )

@app.route("/add_product", methods=["GET","POST"])
def add_product_route():
    if request.method == "POST":
        product_name = request.form["product_name"].strip()
        product_description = request.form["product_description"].strip()
        product_sales = int(request.form["product_sales"])

        error=False

        if not product_name:
            flash("Product name is required")
            error=True            

        elif not 0< product_sales <1000:
            flash("Daily sales must be at least 1.")
            error = True

        if error:
            return render_template(
            "add_product.html",
            product_name=product_name,
            product_description=product_description,
            product_sales=product_sales
            )

        add_product(product_name,product_description,product_sales)
        return redirect(url_for("products"))
            
    return render_template(
        "add_product.html"
    )
@app.route("/add_supplier", methods=["GET","POST"])
def add_supplier_route():
    if request.method == "POST":
        supplier_name = request.form["supplier_name"].strip()
        supplier_email = request.form["supplier_email"].strip()
        supplier_phone = request.form["supplier_phone"].strip()
        supplier_lead = int(request.form["supplier_lead"])
        supplier_house = request.form["supplier_house"].strip()
        supplier_address1 = request.form["supplier_address1"].strip()
        supplier_address2 = request.form["supplier_address2"].strip()
        supplier_county = request.form["supplier_county"].strip()
        supplier_post = request.form["supplier_post"].strip()

        errors=[]
        if not supplier_name:
            errors.append("Supplier Name")

        if not supplier_email:
            errors.append("Email Address")
          
        if not supplier_phone:
            errors.append("Phone Number")

        if not supplier_lead:
            errors.append("Order Lead Time")

        if not supplier_house:
            errors.append("House Name or Number")

        if not supplier_address1:
            errors.append("Address line 1")

        if not supplier_county:
            errors.append("County")

        if not supplier_post:
            errors.append("Post Code")
 


        if errors:
            for error in errors:
                flash(f"{error} is a required field")
            return render_template(
                "add_supplier.html",
                supplier_name = supplier_name,
                supplier_email = supplier_email,
                supplier_phone = supplier_phone,
                supplier_lead = supplier_lead,
                supplier_house = supplier_house,
                supplier_address1 = supplier_address1,
                supplier_address2 = supplier_address2,
                supplier_county = supplier_county,
                supplier_post = supplier_post,
            )
        add_supplier(supplier_name,
                supplier_email,
                supplier_phone,
                supplier_lead,
                supplier_house,
                supplier_address1,
                supplier_address2,
                supplier_county, 
                supplier_post,)
        return redirect(url_for("supplier"))
    return render_template(
        "add_supplier.html"
    )

@app.route("/suppliers")
def suppliers():
    suppliers_list = get_suppliers()
    return render_template(
        "suppliers.html",
        suppliers = suppliers_list
    )
@app.route("/edit_supplier/<int:supplier_id>", methods=["GET","POST"])
def edit_supplier(supplier_id):
    supplier=get_supplier_edit(supplier_id)
    return render_template("edit_supplier.html",supplier=supplier)
    
if __name__ == "__main__":
    app.run(debug=True)