class Customer:
    def __init__(self, customer_id, name, email):
        self.customer_id = customer_id
        self.name = name 
        self.email = email

    def __str__(self):
        return f"ID: {self.customer_id}, Name: {self.name}, Email: {self.email}"

    def __repr__(self):
        return f"Customer(id={self.customer_id}, name='{self.name}', email='{self.email}')"
