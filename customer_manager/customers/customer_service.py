import sqlite3
from customers.customer import Customer
from database import insert_cust, get_all_cust, get_cust_by_id, update_cust_email, delete_cust

class DuplicateEmailError(Exception):
    pass

class CustomerManager:

    def add_customer(self, name, email):
        """
        Add a customer to table

        Args:
            name : name of customer
            email : email of customer

        Return:
            Customer class object 
        """
        try:
            customer_id:int = insert_cust(name, email)
        except sqlite3.IntegrityError:
            raise DuplicateEmailError ("Email already exists")

        customer: Customer = Customer(
            customer_id = customer_id,
            name = name,
            email = email
        )
        return customer
    
    def get_customers(self):
        """ fetch all customer information from table

        Args:
            None
        
        Return:
            A list containing Customer class objects or None
        """
        temp_all_customers_info:list[tuple] = get_all_cust()
        
        temp_customer_list:list[Customer] = []

        if temp_all_customers_info:
            for customer_id, name, email in temp_all_customers_info:
                customer:Customer = Customer(
                    customer_id = customer_id,
                    name = name,
                    email = email
            )
                temp_customer_list.append(customer)
            return temp_customer_list
        
        return []

    def get_customer_using_id(self, customer_id:int):
        """ get customer information by their unique id
        Args:
            customer_id: customer ID
    
        return:
            Customer object or None
        """
        result = get_cust_by_id(customer_id)
        if result is not None:
            customer_id, name, email = result 
            customer:Customer = Customer(
                    customer_id = customer_id,
                    name = name,
                    email = email
            )
            return customer
        return None
    
    def update_customer_email(self, customer_id:int, email:str):
        """
        update a customer email address by searching through customer_id

        Args:
            customer_id = customer ID
            email = new email address
        
        Return:
            True if successfully updated otherwise False
        """
        # return True if result is 1 otherwise False
        try: 
            return update_cust_email(customer_id, email) != 0
        except sqlite3.IntegrityError:
            raise DuplicateEmailError ("Email already exists")


    def delete_customer(self, customer_id:int):
        """
        delete customer row by their customer_id

        Args:
            customer_id = customer id
        
        return:
            True if success or False for failure
        """
        # return True if result is 1 otherwise False
        try:
            return delete_cust(customer_id) != 0
        except sqlite3.IntegrityError:
            raise DuplicateEmailError ("Email already exists")