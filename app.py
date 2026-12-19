from flask import Flask, render_template, request, redirect, url_for, flash
from database import(get_ingredients,
                     get_product,
                     add_product,
                     get_suppliers,
                     add_supplier,
                     get_supplier_edit,
                     update_supplier,
                     get_ingredient_edit,
                     update_ingredient,
                     add_ingredient,
                     delete_record,
                     get_product_edit,
                     get_product_ingredient_edit,
                     update_product,
                     add_ingredient_product_list,
                     add_ingredient_to_product,
                     delete_ingredient_from_pi,
                     update_ingredient_qty,
                     supplier_inventory,
                     not_in_supplier_inventory,
                     add_to_supplier_inventory,
                     supplier_inventory_item,
                     update_supplier_inventory,
                     delete_supplier_inventory,
                     order_list)
from config import SECRET_KEY
import mysql.connector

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

@app.route("/product")
def product():
    product = get_product()
    return render_template(
        "product.html",
        product = product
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
        return redirect(url_for("product"))
            
    return render_template(
        "add_product.html"
    )
@app.route("/ingredient")
def ingredient():
    ingredient_list = get_ingredients()

    return render_template(
        "ingredient.html",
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
        return redirect(url_for("ingredient"))
    return render_template(
        "add_ingredient.html"
    )

# Very similar to add but we are creating a dictionary of the column name and a new values and then
# running our update function feeding the instance id and the dictionary to it.
# the if statment allows us to only update certain fields not all of them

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
        return redirect(url_for("ingredient"))   

    ingredient=get_ingredient_edit(ingredient_id)
    return render_template("edit_ingredient.html",ingredient=ingredient)

@app.route("/supplier")
def suppliers():
    suppliers_list = get_suppliers()
    return render_template(
        "supplier.html",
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
        flash("Supplier updated successfully")
        return redirect(url_for("suppliers"))

    supplier=get_supplier_edit(supplier_id)
    return render_template("edit_supplier.html",supplier=supplier)

#This will handle the deletion of records from any of our three tables
#we use a drop down to select the table we are going to delete from.
# we then redirect back here and use the ifs to determine which we have selected
# and then feed the records back to the page to display the records.
# we set record as empty as the page is expected a value for records and without
# it it would return an error as we would feed it none.
# we use args when the method is get and form when the method is post.
# so because the ingredient has "on delete restrict" we must catch and
# display that error to the user and return them to the main page.
# we use try to do this with except Integrity error which is the error for
# foreign key failures, flash the error and return the user back to the page.
# passing our record_type back to the page so that the record_type remains selected
# with the data already populated.
    
@app.route("/delete_record", methods =["GET","POST"])
def delete_record_route():
    if request.method=="POST":
        record_type = request.form.get("record_type")
        record_id = request.form.get("record_id")
        if record_type == "ingredient":
            record_column = "ingredient_id"
        elif record_type == "product":
            record_column = "product_id"
        else:
            record_column = "supplier_id"#
        try:    
            delete_record(record_type,record_column,record_id)
            flash("Record Deleted")
            if record_type == "supplier":
                record_type = "suppliers"
            return redirect(url_for(record_type))
        except mysql.connector.IntegrityError:
            flash("This record cannont be delete, it is currently in use")
            return redirect(url_for("delete_record_route",record_type = record_type))

    
    record_type=request.args.get("record_type")
    if record_type =="ingredient":
        records = get_ingredients()
    elif record_type =="supplier":
        records = get_suppliers()
    elif record_type == "product":
        records = get_product()
    else:
        records = []
    return render_template(
        "delete_record.html",
        records=records,
        record_type=record_type
    )

@app.route("/manage_product", methods = ["GET","POST"])
def manage_product_route():
    if request.method == "POST":
        action = request.form.get("action")
        if action == "edit_product":
            product_name = request.form.get("product_name","").strip()
            product_description = request.form.get("product_description","").strip()
            product_sales = (request.form.get("product_sales",""))
            product_id = request.form.get("product_id")
            updates = {}
            if product_name:
                updates["name"] = product_name
            if product_description:
                updates["description"] = product_description
            if product_sales:
                updates["daily_sales"] = int(product_sales)
            update_product(product_id, updates)
            flash("Product Updated Successfully")
            return redirect(url_for("product"))
   
        if action == "add_ingredient":
            product_id = request.form.get("product_id")
            ingredient_id = request.form.get("ingredient_id")
            quantity = request.form.get("quantity")
            add_ingredient_to_product(ingredient_id,product_id,quantity)
            flash("Ingredient Added Successfully")
            return redirect(url_for ("manage_product_route", product_id = product_id))

        if action == "delete_ingredient":
            product_id=request.form.get("product_id")
            ingredient_id=request.form.get("ingredient_id")
            delete_ingredient_from_pi(product_id,ingredient_id)
            flash("Ingredient Successfully Deleted")
            return redirect(url_for ("manage_product_route", product_id = product_id))

        if action == "edit_quantity":
            product_id = request.form.get("product_id")
            ingredient_id=request.form.get("ingredient_id")
            quantity = request.form.get("new_quantity")


            update_ingredient_qty(product_id, ingredient_id, quantity)
            flash("Ingredient Updated Successful")
            return redirect(url_for ("manage_product_route", product_id = product_id))


                       
    products = get_product()
    product_id=request.args.get("product_id")
    if product_id:
        product=get_product_edit(product_id)
        ingredients=get_product_ingredient_edit(product_id)
        all_ingredients=add_ingredient_product_list(product_id)
    else:
        product=[]
        ingredients=[]
        all_ingredients=[]
    return render_template(
        "manage_product.html",
        products=products,
        product=product,
        ingredients=ingredients,
        all_ingredients=all_ingredients,
        product_id=product_id,
    )

@app.route("/supplier_inventory", methods = ["GET","POST"])
def supplier_inventory_route():

    if request.method == "POST":
        action = request.form.get("action")
        if action == "add_ingredient":
            supplier_id = request.form.get("supplier_id")
            ingredient_id = request.form.get("ingredient_id")
            pack_size = request.form.get("pack_size")
            cost = request.form.get("cost")
            add_to_supplier_inventory(supplier_id, ingredient_id, pack_size, cost)
            flash("Ingredient Added Succesfully")
            return redirect(url_for("supplier_inventory_route",supplier_id = supplier_id))
        
        if action == "delete":
            print("we are here")
            supplier_id =request.form.get("supplier_id")
            ingredient_id = request.form.get("ingredient_id")
            print(f"the supplier id is {supplier_id}")
            print(f"the ingredient id is {ingredient_id}")
            delete_supplier_inventory(supplier_id,ingredient_id)
            flash("Ingredient Deleted Successfuly")
            return redirect(url_for("supplier_inventory_route",supplier_id=supplier_id))

    supplier_id = request.args.get("supplier_id")
    action = request.form.get("")
    if supplier_id:
        supplier = get_supplier_edit(supplier_id)
        inventory = supplier_inventory(supplier_id) 
        add_ingredient = not_in_supplier_inventory(supplier_id)
    else:
        supplier =[]
        inventory = []
        inventory = []
        add_ingredient = []
    suppliers = get_suppliers()
    return render_template(
        "supplier_inventory.html",
        suppliers = suppliers,
        supplier = supplier,
        inventory = inventory,
        add_ingredient = add_ingredient
    )

@app.route("/update_supplier_inventory/<int:supplier_id>/<int:ingredient_id>", methods= ["GET","POST"])
def update_supplier_inventory_route(supplier_id, ingredient_id):
    if request.method=="POST":
        pack_size= request.form.get("pack_size")
        cost = request.form.get("cost")
        updates ={}
        if pack_size:
            print(f"the pack size is {pack_size}")
            updates["pack_size"]=int(pack_size)
        if cost:
            updates["cost"]=int(cost)
        if updates:
            update_supplier_inventory(supplier_id,ingredient_id,updates)
            flash("Update Successful")
        else:
            flash("please input new detai")

    inventory_item = supplier_inventory_item(supplier_id, ingredient_id)
    return render_template(
        "update_supplier_inventory.html",
        inventory_item=inventory_item
    )

@app.route("/order_list")
def order_list_route():
    orders= order_list()
    return render_template(
        "order.html",
        orders=orders
    )


if __name__ == "__main__":
    app.run(debug=True)