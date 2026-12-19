from customers.customer_service import CustomerManager

cust = CustomerManager()
cust.add_customer("vijay", "vijay@exaample.com")
cust.add_customer("Rahul", "Rahul@exaample.com")
print("")
cust.view_all_customers()

print(cust.delete_customer(3))
print(cust.delete_customer(2))
print("")
cust.view_all_customers()