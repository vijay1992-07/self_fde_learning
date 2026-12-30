import sqlite3
import logging
from customers.customer import Customer
from database import insert_cust, get_all_cust, get_cust_by_id, update_cust_email, delete_cust

logger = logging.getLogger(__name__)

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
        logger.info("Adding new customer")
        try:
            customer_id:int = insert_cust(name, email)
        except sqlite3.IntegrityError:
            logger.warning("Duplicate email rejected for new customer")
            raise DuplicateEmailError ("Email already exists")

        customer: Customer = Customer(
            customer_id = customer_id,
            name = name,
            email = email
        )
        logger.info("Customer added with id: %s", customer_id)
        return customer
    
    def get_customers(self):
        """ fetch all customer information from table

        Args:
            None
        
        Return:
            A list containing Customer class objects or None
        """
        logger.info("Fetching all customers")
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
            logger.info("Fetched %s customers", len(temp_customer_list))
            return temp_customer_list
        
        logger.info("No customers found")
        return []

    def get_customer_using_id(self, customer_id:int):
        """ get customer information by their unique id
        Args:
            customer_id: customer ID
    
        return:
            Customer object or None
        """
        logger.info("Fetching customer with id: %s", customer_id)
        result = get_cust_by_id(customer_id)
        if result is not None:
            customer_id, name, email = result 
            customer:Customer = Customer(
                    customer_id = customer_id,
                    name = name,
                    email = email
            )
            return customer
        logger.warning("Customer id not found: %s", customer_id)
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
        logger.info("Updating email for customer id: %s", customer_id)
        # return True if result is 1 otherwise False
        try: 
            result = update_cust_email(customer_id, email) != 0
            if result:
                logger.info("Email updated for customer id: %s", customer_id)
            else:
                logger.warning("No customer found to update for id: %s", customer_id)
            return result
        except sqlite3.IntegrityError:
            logger.warning("Duplicate email on update for customer id: %s", customer_id)
            raise DuplicateEmailError ("Email already exists")


    def delete_customer(self, customer_id:int):
        """
        delete customer row by their customer_id

        Args:
            customer_id = customer id
        
        return:
            True if success or False for failure
        """
        logger.info("Deleting customer with id: %s", customer_id)
        # return True if result is 1 otherwise False
        try:
            result = delete_cust(customer_id) != 0
            if result:
                logger.info("Customer id %s deleted", customer_id)
            else:
                logger.warning("No customer found to delete for id: %s", customer_id)
            return result
        except sqlite3.IntegrityError:
            logger.warning("Integrity error on delete for customer id: %s", customer_id)
            raise DuplicateEmailError ("Email already exists")