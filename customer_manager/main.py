from customers.customer_service import CustomerManager

manager = CustomerManager()
#customer = manager.add_customer("alex", "alex@exaample.com")

print(manager.delete_customer(3))