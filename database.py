import mysql.connector
#import the variable from our config.py file
from config import DB_CONFIG

#similar to the DB variable this function saves us from having to type out
# #connection = bla bla each time as we can just call get_connection() 

def get_connection():
    connection = mysql.connector.connect(**DB_CONFIG)
    return connection

def get_ingredients():
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    cursor.execute("Select * From ingredient")
    ingredients = cursor.fetchall()
    cursor.close()
    connection.close()
    return ingredients

def get_products():
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    cursor.execute("Select * From product")
    products = cursor.fetchall()
    cursor.close()
    connection.close()
    return products

def get_suppliers():
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    cursor.execute("SELECT * FROM supplier")
    suppliers = cursor.fetchall()
    cursor.close()
    connection.close()
    return suppliers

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
