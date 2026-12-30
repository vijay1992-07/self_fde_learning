from fastapi.testclient import TestClient
from api import app

client = TestClient(app)

def test_get_customers(test_database):
    response = client.get("/customers")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)

def test_empty_database_table(test_database):
    response = client.get("/customers")
    assert response.status_code == 200

def test_add_customer(test_database):
    response = client.post("/customers", json={"name":"lehman", "email": "lehman@example.com"})
    assert response.status_code == 201
    assert (response.json())["name"] == "lehman"
    assert (response.json())["email"] == "lehman@example.com"


def test_verifying_duplicate_email_exception(test_database):
    response = client.post("/customers", json={"name":"lehman", "email": "lehman@example.com"})
    assert response.status_code == 201
    response = client.post("/customers", json={"name":"lehman", "email": "lehman@example.com"})
    assert response.status_code == 409

def test_invalid_email_address(test_database):
    response = client.post("/customers", json={"name":"lehman", "email": "NA"})
    assert response.status_code == 422
    assert response.json()["detail"][0]["loc"][1] == "email"