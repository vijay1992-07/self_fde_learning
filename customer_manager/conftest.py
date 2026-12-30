import pytest
import os 
from database import init_db

@pytest.fixture
def test_database(monkeypatch, tmp_path):
    db_path = tmp_path/"test_customers.db"
    monkeypatch.setenv(
        "CUSTOMER_DB_PATH",
        str(db_path)
    )
    
    init_db()