import sqlite3

def get_connection():
    """Create and return a SQLite database connection"""
    connection = sqlite3.connect("customers.db")
    return connection

def insert_customer(name:str, email:str):
    """ insert a customer name and email into customers table"""
    connection = get_connection()
    
    try:
        cursor = connection.cursor()
    
        cursor.execute(
            """
            INSERT INTO customers (name, email)
            VALUES (?, ?)
            """,
            (name, email)
        )
        connection.commit()
        customer_id = cursor.lastrowid
        return customer_id
    except sqlite3.IntegrityError:
        raise    
    finally:
        connection.close()
    
    

if __name__ == "__main__":
    customer_id = insert_customer("vijay", "vijay@example.com")
    print(customer_id)