import mysql.connector
#import the variable from our config.py file
from config import DB_CONFIG

#similar to the DB variable this function saves us from having to type out
# #connection = bla bla each time as we can just call get_connection() 

def get_connection():
    connection = mysql.connector.connect(**DB_CONFIG)
    return connection

# The below functions get the info from our tables.
# connection is calling our get_connection funtion above to connect to the database.
# cursor allows python to execute sql to the database with (dictionary=TRUE) telling
# cursor to return the values as a dictionary rather than a tuple and cursor.execute
# tells it to execute the following sql.
# we then store the values in our variable (=cursor.fetchall()) and return it
# we must then close both the cursor and the connection and it should be done in this order

def get_ingredients():
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    cursor.execute("Select * From ingredient")
    ingredients = cursor.fetchall()
    cursor.close()
    connection.close()
    return ingredients

def get_product():
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    cursor.execute("Select * From product")
    product = cursor.fetchall()
    cursor.close()
    connection.close()
    return product

def get_suppliers():
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    cursor.execute("SELECT * FROM supplier")
    suppliers = cursor.fetchall()
    cursor.close()
    connection.close()
    return suppliers

#these are called in our app.py file, feeding values into them
# we use %s so to prevent sql injections
#the values we store in the values varialve are fed into the %s in the order in 
# which they are stored
#connection.commit is required to save the changes as tehy are not stored automatically.

def add_product(product_name, product_description, product_sales):
    connection = get_connection()
    cursor = connection.cursor()
    sql = """
        INSERT INTO product (name, description, daily_sales)
        VALUES (%s, %s, %s)
    """
    values =(product_name, product_description, product_sales)
    cursor.execute(sql,values)
    connection.commit()
    cursor.close()
    connection.close()

def add_supplier(supplier_name,
                 supplier_email,
                 supplier_phone,
                 supplier_lead,
                 supplier_house,
                 supplier_address1,
                 supplier_address2,
                 supplier_county,
                 supplier_post):
    connection = get_connection()
    cursor = connection.cursor()
    sql = """
        INSERT INTO supplier (
        name,
        email,
        phone_number,
        order_lead_time,
        house_number,
        address_line_1,
        address_line_2,
        county,
        post_code)
        VALUES(%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
    values = (supplier_name,
                 supplier_email,
                 supplier_phone,
                 supplier_lead,
                 supplier_house,
                 supplier_address1,
                 supplier_address2,
                 supplier_county,
                 supplier_post)
    cursor.execute(sql, values)
    connection.commit()
    cursor.close()
    connection.close()

def add_ingredient(ingredient_name,
                   ingredient_stock):
    connection =get_connection()
    cursor = connection.cursor()
    sql ="""
        INSERT INTO ingredient
        (name,
        current_stock)
        VALUES (%s,%s)
        """
    values = (ingredient_name,
              ingredient_stock)
    cursor.execute(sql,values)
    connection.commit()
    cursor.close()
    connection.close()

# This gets our single supplier information for editing, same as above but you can see its
# cursor.fetchone()

def get_supplier_edit(supplier_id):
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    sql = ("SELECT * FROM supplier where supplier_id = %s")
    values = (supplier_id,)
    cursor.execute(sql,values)
    supplier = cursor.fetchone()
    cursor.close()
    connection.close()
    return supplier


# updates is a dictionary so,
# we must convert the values to a tupple as that is how the mysql connecter.
# read them to be input into the values (%s).
# the updates fed into the function is a dictionary of the column name and the value
#  (e.g name, fish_sauce).
# we then join the the column name and =s% with ", " so we get "name =%s, current_stock=%s, ".
# you can see then when we feed that into the sql it becomes
# UPDATE supplier SET name =%s, current_stock =%s, WHERE supplier_id = %s.
# values then feed into those %s .
# we grab our values from our updates dictionary but have to convert it to a tuple as it is 
# still a dictionary object.
# all this is in aid of being able to execute a variable number of commands,
# so updating only name and lead time from a supplier.


def update_supplier(supplier_id, updates):
    if not updates:
        return
    columns = ", ".join(f"{column} = %s" for column in updates)
    sql = f"""
    UPDATE supplier 
    SET {columns}
    WHERE supplier_id = %s"""
    values = tuple(updates.values()) + (supplier_id,)
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(sql,values)
    cursor.close()
    connection.commit()
    connection.close()

# same as above but for ingredient

def get_ingredient_edit(ingredient_id):
    connection=get_connection()
    cursor = connection.cursor(dictionary=True)
    sql=("SELECT * FROM ingredient where ingredient_id = %s")
    values = (ingredient_id,)
    cursor.execute(sql,values)
    ingredient = cursor.fetchone()
    cursor.close()
    connection.close()
    return ingredient


def update_ingredient(ingredient_id,updates):
    if not updates:
        return
    columns =", ".join(f"{column} = %s" for column in updates)
    sql = f"""
    UPDATE ingredient
    SET {columns}
    where ingredient_id = %s
    """
    values = tuple(updates.values()) + (ingredient_id,)
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(sql,values)
    cursor.close()
    connection.commit()
    connection.close()

def get_product_edit(product_id):
    connection=get_connection()
    cursor = connection.cursor(dictionary=True)
    sql=("SELECT * FROM product WHERE product_id = %s")
    values = (product_id,)
    cursor.execute(sql,values)
    product = cursor.fetchone()
    cursor.close()
    connection.close()
    return product


def update_product(product_id, updates):
    if not updates:
        return
    columns =", ".join(f"{column} = %s" for column in updates)
    sql = f"""
    UPDATE product
    set {columns}
    where product_id = %s
    """
    values = tuple(updates.values()) + (product_id,)
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(sql,values)
    cursor.close()
    connection.commit()
    connection.close()

# Delete Item %s can only star values we can not pass table or column names to it.
# we have (record_id,) in paranthesis with a coma at the end so that it converts to a
# tupple which is required for this to work.
# an exention of our integrity check in ap.py we try to execute the sql and comit it,
# if it failes we rollback the commit and then close the connections, the function in
# app.py deals with displaying the error to the user.
# raise is a python function, it re-raised the error and pushes it down the stack
# looking for another except block to handle it which it finds in the function that called
# this one.

def delete_record(table,column,record_id):
    sql=f"""
    DELETE FROM {table}
    WHERE {column} = %s"""
    values =(record_id,)
    connection = get_connection()
    cursor = connection.cursor()
    try:
        cursor.execute(sql,values)
        connection.commit()
    except mysql.connector.IntegrityError:
        connection.rollback()
        raise
    cursor.close()
    connection.close()

def get_product_ingredient_edit(product_id):
    sql =f"""SELECT p.product_id, i.ingredient_id, i.name, pi.quantity FROM product p
    INNER JOIN product_ingredient pi
    ON p.product_id = pi.product_id
    INNER JOIN ingredient i
    on pi.ingredient_id = i.ingredient_id
    WHere p.product_id = %s"""
    values = (product_id,)
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    cursor.execute(sql,values)
    ingredients = cursor.fetchall()
    # connection.commit()
    cursor.close()
    connection.close()
    return ingredients



def add_ingredient_product_list(product_id):
    sql="""
    Select i.ingredient_id, i.name
    FROM ingredient i
    WHERE NOT EXISTS (
    SELECT 1
    FROM product_ingredient pi
    WHERE pi.ingredient_id = i.ingredient_id
    AND pi.product_id = %s)"""
    values = (product_id,)
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    cursor.execute(sql,values)
    all_ingredients = cursor.fetchall()
    cursor.close()
    connection.close()
    return all_ingredients


def add_ingredient_to_product(
        ingredient_id,
        product_id, 
        quantity):
    sql = """
    INSERT INTO product_ingredient
    (ingredient_id, product_id, quantity)
    VALUES(%s, %s, %s)"""
    values =(ingredient_id, product_id, quantity)
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(sql,values)
    cursor.close()
    connection.commit()
    connection.close()

def delete_ingredient_from_pi(product_id,ingredient_id):
    sql ="""
    DELETE FROM product_ingredient
    WHERE product_id = %s
    AND ingredient_id = %s
    """
    values = (product_id,ingredient_id)
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(sql,values)
    cursor.close()
    connection.commit()
    connection.close()

def update_ingredient_qty(product_id,ingredient_id,quantity):
    sql = """
    UPDATE product_ingredient
    SET quantity = %s
    WHERE product_id = %s AND ingredient_id = %s"""
    values = (quantity, product_id, ingredient_id)
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(sql,values)
    cursor.close()
    connection.commit()
    connection.close()

def supplier_inventory(supplier_id):
    sql ="""SELECT s.supplier_id, 
    i.ingredient_id, i.name, 
    si.pack_size, si.price FROM supplier s 
    INNER JOIN supplier_inventory si
    ON s.supplier_id  = si.supplier_id
    INNER JOIN ingredient i
    ON si.ingredient_id = i.ingredient_id
    WHERE s.supplier_id =%s
    """
    values = (supplier_id,)
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    cursor.execute(sql,values)
    inventory=cursor.fetchall()
    cursor.close()
    connection.close()
    return inventory

def not_in_supplier_inventory(supplier_id):
    sql="""SELECT i.ingredient_id, i.name
    FROM ingredient i
    WHERE NOT EXISTS(
    SELECT 1
    FROM supplier_inventory si
    WHERE si.ingredient_id = i.ingredient_id
    AND si.supplier_id =%s);
    """
    values=(supplier_id,)
    connection=get_connection()
    cursor=connection.cursor(dictionary=True)
    cursor.execute(sql,values)
    add_inventory = cursor.fetchall()
    cursor.close()
    connection.close()
    return add_inventory

def add_to_supplier_inventory(supplier_id, ingredient_id, pack_size, cost):
    sql ="""INSERT INTO supplier_inventory
    VALUES (%s, %s, %s, %s)
    """
    values =(supplier_id, ingredient_id, pack_size, cost)
    connection=get_connection()
    cursor=connection.cursor()
    cursor.execute(sql,values)
    connection.commit()
    cursor.close()
    connection.close()

def update_supplier_inventory(supplier_id, ingredient_id, updates):
    if not updates:
        return
    columns =", ".join(f"{column} =%s" for column in updates)
    sql=f"""
    UPDATE supplier_inventory
    SET {columns}
    where supplier_id = %s AND ingredient_id = %s"""

    values = tuple(updates.values()) +(supplier_id, ingredient_id)
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(sql,values)
    cursor.close()
    connection.commit()
    connection.close()

def supplier_inventory_item(supplier_id, ingredient_id):
    sql ="""SELECT s.supplier_id, 
    i.ingredient_id, i.name, 
    si.pack_size, si.price FROM supplier s 
    INNER JOIN supplier_inventory si
    ON s.supplier_id  = si.supplier_id
    INNER JOIN ingredient i
    ON si.ingredient_id = i.ingredient_id
    WHERE s.supplier_id =%s AND i.ingredient_id = %s
    """
    values = (supplier_id,ingredient_id)
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    cursor.execute(sql,values)
    inventory=cursor.fetchone()
    cursor.close()
    connection.close()
    return inventory

def delete_supplier_inventory(supplier_id, ingredient_id):
    sql="""DELETE FROM supplier_inventory
        WHERE supplier_id =%s AND ingredient_id = %s"""
    values = (supplier_id, ingredient_id)
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(sql,values)
    connection.commit()
    cursor.close()
    connection.close()

def order_list():
    sql = """WITH required_stock AS (
    	SELECT
    		i.ingredient_id,
    		i.name AS ingredient_name,
    		i.current_stock,
    		SUM(p.daily_sales*pi.quantity*7)-i.current_stock AS required_stock
    		From ingredient i
    		JOIN product_ingredient pi
    			ON pi.ingredient_id = i.ingredient_id
    		JOIN product p
    			ON p.product_id = pi.product_id
    		GROUP BY i.ingredient_id
    		HAVING i.current_stock < required_stock
    ),

    supplier_options AS(
    	SELECT
    		CEIL(rs.required_stock/si.pack_size) AS order_qty,
    		CEIL(rs.required_stock/si.pack_size)*si.price AS total_cost,
    		rs.ingredient_name AS ingredient_name,
    		rs.ingredient_id,
    		s.name AS supplier_name,
    		s.supplier_id,
    
    
    		ROW_NUMBER()OVER(
    			PARTITION BY rs.ingredient_id
    			ORDER BY ((si.pack_size*si.price)*required_stock)) as suplier_rank
    	FROM required_stock rs
    	JOIN supplier_inventory si
    		ON rs.ingredient_id = si.ingredient_id
    	JOIN supplier s
    		ON si.supplier_id = s.supplier_id
    )
    Select supplier_id,
    	supplier_name,
    	ingredient_id,
    	ingredient_name,
    	so.order_qty,
    	so.total_cost,
    	SUM(so.total_cost) OVER(PARTITION BY supplier_id) as supplier_cost
    
    FROM supplier_options so;
    """		
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    cursor.execute(sql)
    order = cursor.fetchall()
    cursor.close()
    connection.close()
    return order
