from fastapi import FastAPI, HTTPException
from customers.customer_service import CustomerManager
from schemas import CustomerCreate

app = FastAPI()

cust = CustomerManager()

#This function is needed because when a customer is added its added as an object to Customer class and object cannot be returned thus converted to dict
def obj_to_dict(obj):
    return {
        "customer_ID":obj.customer_id,
        "name":obj.name,
        "email":obj.email
    }

@app.get("/")
def home():
    return {"message":"Customer management API is running"}

@app.post("/customers", status_code=201)
def create_customer(customer:CustomerCreate):
    new_customer = cust.add_customer(
        name = customer.name,
        email = customer.email
    )

    return obj_to_dict(new_customer)


@app.get("/customers")
def get_all_customers():
    temp = cust.view_all_customers()
    if temp is not None:
        return [obj_to_dict(c) for c in temp]
    return {"message":"No customer exists"} 

@app.get("/customers/{customer_id}")
def get_a_customer(customer_id:int):
    temp = cust.search_customer(customer_id)
    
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