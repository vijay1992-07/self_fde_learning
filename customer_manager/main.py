from customers.customer_service import CustomerManager

manager = CustomerManager()
customer = manager.add_customer("Ruby", "Ruby@exaample.com")
print(customer)
