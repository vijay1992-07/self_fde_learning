from fastapi import FastAPI, HTTPException
from customers.customer_service import CustomerManager, DuplicateEmailError
from schemas import CustomerCreate, CustomerUpdate

app = FastAPI()

cust = CustomerManager()

#This function is needed because when a customer is added its added as an object to Customer class and object cannot be returned thus converted to dict
def obj_to_dict(obj):
    return {
        "customer_id":obj.customer_id,
        "name":obj.name,
        "email":obj.email
    }

@app.get("/")
def home():
    return {"message":"Customer management API is running"}

@app.post("/customers", status_code=201)
def create_customer(customer:CustomerCreate):
    try:
        new_customer = cust.add_customer(
        name = customer.name,
        email = customer.email
    )
    except DuplicateEmailError:
        raise HTTPException(
            status_code = 409,
            detail = "customer email already exists"
        )
    return obj_to_dict(new_customer)

@app.put("/customers/{customer_id}")
def update_customer(customer_id:int, customer: CustomerUpdate):
    try:
        if cust.update_customer_email(customer_id, customer.email):
            return {"message": "Customer email updated successfully"}
        else:
            raise HTTPException(
                status_code=404,
                detail="Customer not found"
            )
    except DuplicateEmailError:
        raise HTTPException(
            status_code = 409,
            detail = "customer email already exists"
        )

@app.get("/customers")
def get_all_customers():
    temp = cust.get_customers()
    if temp:
        return [obj_to_dict(c) for c in temp]


@app.get("/customers/{customer_id}")
def get_a_customer(customer_id:int):
    temp = cust.get_customer_using_id(customer_id)
    
    if temp is None:
        raise HTTPException(
            status_code=404,
            detail="customer id not found"
        )
    
    return obj_to_dict(temp)


@app.delete("/customers/{customer_id}")
def delete_a_customer(customer_id:int):
    deleted = cust.delete_customer(customer_id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="customer id not found"
        )
    return {"message":"customer id deleted successfully"}