DB_CONFIG = {
    "host": "localhost",
    "user": "blundering_baker",
    "password": "NbethellProject#01",
    "database": "bakery"
}

# we use this to provide the connection details, we retrieve the variable elsewhere
# like the database.py to provide the connection details. it saves us having to 
# repeatedly have to type out the details and allows us to keep them secure, this
# file is added to .gitignore in order to not add upload the password