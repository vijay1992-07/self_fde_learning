import logging
from customers.customer_service import CustomerManager

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s %(message)s"
)

manager = CustomerManager()
customer = manager.get_customers()
print(customer)