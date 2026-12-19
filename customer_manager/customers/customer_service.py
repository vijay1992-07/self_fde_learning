from customers.customer import Customer

class CustomerManager:
    customer_id = 1

    def __init__(self):
        self.customers = []
        

    def add_customer(self, name, email):
        customer = Customer(
            customer_id = CustomerManager.customer_id,
            name = name,
            email = email
        )
        self.customers.append(customer)
        CustomerManager.customer_id+=1
        return customer

    def view_all_customers(self):
        if not self.customers:
            print("No customers exists")
            return
        for customer in self.customers:
            print(customer)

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
                    return ("Customer deleted successfully")
                
            return ("Requested customer ID does not exists")
        else:
            return ("No customers available")

