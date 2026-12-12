from flask import Flask, render_template, request, redirect, url_for, flash
from database import(get_ingredients,
                     get_products,
                     add_product,
                     get_suppliers,
                     add_supplier,
                     get_supplier_edit,
                     update_supplier,
                     get_ingredient_edit,
                     update_ingredient,
                     add_ingredient)
from config import SECRET_KEY

# start flask and use the secret key from the config file
app = Flask(__name__)
app.secret_key = SECRET_KEY

# the below creates our home page (index.html) it read from our template folder, this is a default behaviour
# if it can be changed I have no idea how.
# render_template finds the html in this case index.html and can be used
# to pass data to it in this example name and ingredients.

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

# this is where it gets interesting.
# this is for our add product page by defaul all thse can do is GET info from our database.
# as we want to post new data on our "add product" page we need to state that with methods =["POST"]
# on the add_product page there is form that calls this function again but with the method as "POST".
# that will cause the if statement to run, when its first called the if is bypassed and it just runs
# the render template at the bottom similar to the others. explination coninued in add_ingredients
# as add products is currently incomplete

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
        flash("Product added successfully")
        return redirect(url_for("products"))
            
    return render_template(
        "add_product.html"
    )
@app.route("/ingredients")
def ingredients():
    ingredient_list = get_ingredients()

    return render_template(
        "ingredients.html",
        ingredients = ingredient_list
    )

# so each input has been named e.g (name ="ingredient_name")
# we store the info in the input in a variable, the info is always returned as a string so in stock we convert it to an integer.
# this can obviously lead to problems if we try to convert non ints to an int however we have enforced positive numbers in our html
# so this shouldn't be a problem. I believe its best practice to have some validation here incase they can bypass the forms however
# for the scope of this assignement its probably excessive.
# we do however check that they have not input just spaces as the .strip will remove them and cause problems.
# we create a list, and check each variable for no value, appending ot that list a string like "ingredient name"
# then if the erros list is not FALSE meaning we have caught an empty imput we flash an error message.
# flash is a special thingy that is called in our base.html which is then displayed on the page.
# if there is no error we call our database function from database.py and feed it the variables we got from the form.
# we then flash a success message and redirect to the ingredients page.
# we use redirect here as it calls the function associated with that page,
# our render template expects arguments in this case it needs the list of ingredients so we would need to input that aswell.
# redirect removes the need for that.

@app.route("/add_ingredients", methods=["GET","POST"])
def add_ingredient_route():
    if request.method == "POST":
        ingredient_name=request.form["ingredient_name"].strip()
        ingredient_stock=int(request.form["ingredient_stock"].strip())

        errors=[]
        if not ingredient_name:
            errors.append("Ingredient Name")
        if not ingredient_stock:
            errors.append("Current Stock")

        if errors:
            for error in errors:
                flash(f"{error} is a required field")
            return render_template(
                "add_ingredient.html",
                ingredient_name = ingredient_name,
                ingredient_stock = ingredient_stock
            )
        add_ingredient(ingredient_name,
                       ingredient_stock)
        flash("Ingredient added succesfully")
        return redirect(url_for("ingredients"))
    return render_template(
        "add_ingredient.html"
    )

# Niall start here, after this explain our base.html and we are there.

@app.route("/edit_ingredient/<int:ingredient_id>",methods =["GET","POST"])
def edit_ingredient(ingredient_id):
    if request.method == "POST":
        ingredient_name = request.form.get("ingredient_name","").strip()
        ingredient_stock = request.form.get("ingredient_stock","").strip()
        updates={}
        if ingredient_name:
            updates["name"] = ingredient_name
        if ingredient_stock:
            updates["current_stock"] = ingredient_stock
        update_ingredient(ingredient_id, updates)
        flash("Ingredient updated succesfully")
        return redirect(url_for("ingredients"))   

    ingredient=get_ingredient_edit(ingredient_id)
    return render_template("edit_ingredient.html",ingredient=ingredient)

@app.route("/suppliers")
def suppliers():
    suppliers_list = get_suppliers()
    return render_template(
        "suppliers.html",
        suppliers = suppliers_list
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
        flash("Supplier added succesfully")
        return redirect(url_for("suppliers"))
    return render_template(
        "add_supplier.html"
    )

@app.route("/edit_supplier/<int:supplier_id>", methods=["GET","POST"])
def edit_supplier(supplier_id):
    if request.method == "POST":
        supplier_name = request.form.get("supplier_name","").strip()
        supplier_email = request.form.get("supplier_email","").strip()
        supplier_phone = request.form.get("supplier_phone","").strip()
        supplier_lead = request.form.get("supplier_lead","").strip()
        supplier_house = request.form.get("supplier_house","").strip()
        supplier_address1 = request.form.get("supplier_address1","").strip()
        supplier_address2 = request.form.get("supplier_address2","").strip()
        supplier_county = request.form.get("supplier_county","").strip()
        supplier_post = request.form.get("supplier_post","").strip()
        updates={}
        if supplier_name:
            updates["name"] = supplier_name
        if supplier_email:
            updates["email"] = supplier_email
        if supplier_phone:
            updates["phone_number"] = supplier_phone
        if supplier_lead:
            updates["order_lead_time"] = int(supplier_lead)
        if supplier_house:
            updates["house_number"] = supplier_house
        if supplier_address1:
            updates["address_line_1"] = supplier_address1
        if supplier_address2:
            updates["address_line_2"] = supplier_address2
        if supplier_county:
            updates["county"] = supplier_county
        if supplier_post:
            updates["post_code"] = supplier_post
        update_supplier(supplier_id, updates)
        flash("Supplier updated succesfully")
        return redirect(url_for("suppliers"))

    supplier=get_supplier_edit(supplier_id)
    return render_template("edit_supplier.html",supplier=supplier)
    


if __name__ == "__main__":
    app.run(debug=True)