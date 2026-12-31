import logging
from fastapi import FastAPI, HTTPException
from customers.customer_service import CustomerManager, DuplicateEmailError
from schemas import CustomerCreate, CustomerUpdate
from database import init_db

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s %(message)s"
)

logger = logging.getLogger(__name__)

app = FastAPI()

cust = CustomerManager()

#This function is needed because when a customer is added its added as an object to Customer class and object cannot be returned thus converted to dict
def obj_to_dict(obj):
    return {
        "customer_id":obj.customer_id,
        "name":obj.name,
        "email":obj.email
    }

@app.on_event("startup")
def startup_event():
    init_db()

@app.get("/")
def home():
    logger.info("Health check endpoint called")
    return {"message":"Customer management API is running"}

@app.post("/customers", status_code=201)
def create_customer(customer:CustomerCreate):
    logger.info("Request to create new customer")
    try:
        new_customer = cust.add_customer(
        name = customer.name,
        email = customer.email
    )
    except DuplicateEmailError:
        logger.warning("Duplicate email on create for a new customer")
        raise HTTPException(
            status_code = 409,
            detail = "customer email already exists"
        )
    logger.info("Customer created with id: %s", new_customer.customer_id)
    return obj_to_dict(new_customer)

@app.put("/customers/{customer_id}")
def update_customer(customer_id:int, customer: CustomerUpdate):
    logger.info("Request to update email for customer id: %s", customer_id)
    try:
        if cust.update_customer_email(customer_id, customer.email):
            logger.info("Email updated for customer id: %s", customer_id)
            return {"message": "Customer email updated successfully"}
        else:
            logger.warning("Customer id not found for update: %s", customer_id)
            raise HTTPException(
                status_code=404,
                detail="Customer not found"
            )
    except DuplicateEmailError:
        logger.warning("Duplicate email on update for customer id: %s", customer_id)
        raise HTTPException(
            status_code = 409,
            detail = "customer email already exists"
        )

@app.get("/customers")
def get_all_customers():
    logger.info("Request to fetch all customers")
    temp = cust.get_customers()
    logger.info("Returning %s customers", len(temp))
    return [obj_to_dict(c) for c in temp]

@app.get("/customers/{customer_id}")
def get_a_customer(customer_id:int):
    logger.info("Request to fetch customer id: %s", customer_id)
    temp = cust.get_customer_using_id(customer_id)
    
    if temp is None:
        logger.warning("Customer id not found: %s", customer_id)
        raise HTTPException(
            status_code=404,
            detail="customer id not found"
        )
    
    return obj_to_dict(temp)


@app.delete("/customers/{customer_id}")
def delete_a_customer(customer_id:int):
    logger.info("Request to delete customer id: %s", customer_id)
    deleted = cust.delete_customer(customer_id)

    if not deleted:
        logger.warning("Customer id not found for deletion: %s", customer_id)
        raise HTTPException(
            status_code=404,
            detail="customer id not found"
        )
    logger.info("Customer id %s deleted successfully", customer_id)
    return {"message":"customer id deleted successfully"}