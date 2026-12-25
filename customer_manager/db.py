import sqlite3

connection = sqlite3.connect("customers.db")

cursor = connection.cursor()

# Creating the table
#cursor.execute(
#    """
#    CREATE TABLE IF NOT EXISTS customers(
#    customer_id INTEGER PRIMARY KEY,
#    name TEXT NOT NULL,
#    email TEXT UNIQUE NOT NULL
#    )
#    """
#)

#connection.commit()


# Validating if customer table exists with with sqlite default catalog sqlite_master
#cursor.execute(""" 
#    SELECT name
#    FROM sqlite_master
#    WHERE type = 'table'
#""")

#print(cursor.fetchall())

#cursor.execute(
#    """
#    INSERT INTO customers (name, email)
#    VALUES (?, ?)""",
#    ("Ankita", "Ankita@example.com")
#)

#connection.commit()

#print("customer inserted successfully")

# print all row from table
#cursor.execute("""SELECT * FROM customers""")

#print(cursor.fetchall())

# Update a row
#cursor.execute(
#    """ UPDATE customers
#    SET email = ?
#    WHERE customer_id = ?""",
#    ("ankita.new@example.com", 2)
#)

#connection.commit()

#cursor.execute("""SELECT * FROM customers
#WHERE customer_id = ? """, (2,))

#print(cursor.fetchall())

# Delete customer
cursor.execute(
    """DELETE FROM customers
    WHERE customer_id = ? 
    """,
    (1,)
)
connection.commit()
print("customer deleted successfully")

cursor.execute("""SELECT * FROM customers""")
print(cursor.fetchall())
connection.close()