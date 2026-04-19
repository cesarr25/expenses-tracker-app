import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.main import app
from app.database import Base, get_db
from datetime import date

SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

client = TestClient(app)

@pytest.fixture(autouse=True)
def setup_db():
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)

def test_create_expense():
    response = client.post(
        "/expenses/",
        json={"item_name": "Lunch", "amount": 15.5, "date": str(date.today()), "category": "Food"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["item_name"] == "Lunch"
    assert data["amount"] == 15.5
    assert data["category"] == "Food"

def test_read_expenses():
    client.post(
        "/expenses/",
        json={"item_name": "Lunch", "amount": 15.5, "date": str(date.today()), "category": "Food"},
    )
    response = client.get("/expenses/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["item_name"] == "Lunch"

def test_monthly_report():
    today = date.today()
    client.post(
        "/expenses/",
        json={"item_name": "Lunch", "amount": 10.0, "date": str(today), "category": "Food"},
    )
    client.post(
        "/expenses/",
        json={"item_name": "Netflix", "amount": 15.0, "date": str(today), "category": "Subscriptions"},
    )
    
    response = client.get(f"/reporting/monthly/?year={today.year}&month={today.month}")
    assert response.status_code == 200
    data = response.json()
    assert data["total_spending"] == 25.0
    assert data["category_breakdown"]["Food"] == 10.0
    assert data["category_breakdown"]["Subscriptions"] == 15.0

def test_update_expense():
    # Create
    create_res = client.post(
        "/expenses/",
        json={"item_name": "Lunch", "amount": 10.0, "date": str(date.today()), "category": "Food"},
    )
    expense_id = create_res.json()["id"]

    # Update
    update_res = client.put(
        f"/expenses/{expense_id}",
        json={"item_name": "Fancy Lunch", "amount": 20.0, "date": str(date.today()), "category": "Food"},
    )
    assert update_res.status_code == 200
    data = update_res.json()
    assert data["item_name"] == "Fancy Lunch"
    assert data["amount"] == 20.0

def test_delete_expense():
    # Create
    create_res = client.post(
        "/expenses/",
        json={"item_name": "Lunch", "amount": 10.0, "date": str(date.today()), "category": "Food"},
    )
    expense_id = create_res.json()["id"]

    # Delete
    delete_res = client.delete(f"/expenses/{expense_id}")
    assert delete_res.status_code == 200
    
    # Verify gone
    get_res = client.get("/expenses/")
    assert len(get_res.json()) == 0
