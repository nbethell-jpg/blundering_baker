import mysql.connector
#import the variable from our config.py file
from config import DB_CONFIG

#similar to the DB variable this function saves us from having to type out
# #connection = bla bla each time as we can just call get_connection() 

def get_connection():
    connection = mysql.connector.connect(**DB_CONFIG)
    return connection

# The below functions get the info from our tables.
# connection is calling our get_connection funtion above to connect to the databse.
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


# Delete Item %s can only star values we can not pass table or column names to it.
# we have (record_id,) in paranthesis with a coma at the end so that it converts to a
# tupple which is required for this to work.


def delete_record(table,column,record_id):
    sql=f"""
    DELETE FROM {table}
    WHERE {column} = %s"""
    values =(record_id,)
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(sql,values)
    cursor.close()
    connection.commit()
    connection.close()

