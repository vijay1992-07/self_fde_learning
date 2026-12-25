from customers.customer import Customer
from database import insert_customer

class CustomerManager:

    def add_customer(self, name, email):
        customer_id:int = insert_customer(name, email)

        customer: Customer = Customer(
            customer_id = customer_id,
            name = name,
            email = email
        )
        return customer

    def view_all_customers(self):
        if not self.customers:
            print("No customers exists")
            return None 
        return self.customers

    def search_customer(self, customer_id):
        if not isinstance(customer_id, int):
            raise ValueError("Customer ID must be integer")

        for customer in self.customers:
            if customer.customer_id == customer_id:
                return customer
        return None

    def delete_customer(self, customer_id):
        if not isinstance(customer_id, int):
            raise ValueError("Customer ID must be integer")

        if self.customers:
            for index, customer in enumerate(self.customers):
                if customer.customer_id == customer_id:
                    del self.customers[index]
                    return True
            return False

