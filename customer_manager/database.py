import sqlite3
import os 
import logging 

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)

logger = logging.getLogger(__name__)

def init_db():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS customers(
        customer_id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL
        )
        """
    )
    connection.commit()
    connection.close()


def get_connection():
    """Create and return a SQLite database connection"""
    db_path = os.getenv("CUSTOMER_DB_PATH", "customers.db")
    
    logger.info("Establishing database connection")
    
    connection = sqlite3.connect(db_path)
    
    logger.info("Database connection established")
    
    return connection

def insert_cust(name:str, email:str):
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
        logger.exception("Failed to insert customer into database")
        raise    
    finally:
        connection.close()

def get_all_cust():
    """ return all customer in the database table"""
    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute(
            """SELECT * FROM customers"""
        )
        return cursor.fetchall()
    finally:
        connection.close()
    
def get_cust_by_id(customer_id:int):
    """ get customer information by their unique id
    Args:
        customer_id: customer ID
    
    return:
        A tuple or None
    """
    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute(
            """SELECT * FROM customers
            WHERE customer_id = ?
            """,
            (customer_id,)
        )
        return cursor.fetchone()
    finally:
        connection.close()

def update_cust_email(customer_id:int, email:str):
    """
    update email address of a customer which is identified by customer_id

    Args:
        customer_id = customer ID
        email = new email address

    Return:
        if success then number of row updated which should be 1 or 0 if failure
    """
    
    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            UPDATE customers
            SET email = ?
            WHERE customer_id = ?
            """,
            (email, customer_id)
        )
        connection.commit()
        return cursor.rowcount
    except sqlite3.IntegrityError:
        raise
    finally:
        connection.close()

def delete_cust(customer_id:int):
    """
    delete customer record which is identified by customer_id

    Args:
        customer_id = customer ID

    Return:
        if success then number of row deleted which should be 1 or 0 if failure
    """
    
    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            DELETE FROM customers
            WHERE customer_id = ? 
            """,
            (customer_id,)
        )
        connection.commit()
        return cursor.rowcount
    finally:
        connection.close()

if __name__ == "__main__":
    get_connection()


