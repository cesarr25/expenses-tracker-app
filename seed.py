from sqlalchemy.orm import Session
from app.database import SessionLocal, engine
from app import models, schemas
from datetime import date, timedelta
import random

def seed():
    db = SessionLocal()
    models.Base.metadata.create_all(bind=engine)

    items = [
        ("Coffee", 5.5, "Food"),
        ("Rent", 1200.0, "Rent"),
        ("Netflix", 15.99, "Subscriptions"),
        ("Gasoline", 50.0, "Fuel"),
        ("Dinner", 45.0, "Food"),
        ("Concert", 120.0, "Entertainment"),
        ("Milk & Eggs", 12.0, "Groceries"),
        ("Electric Bill", 85.0, "Utilities")
    ]

    for name, amount, category in items:
        # Create some random dates in the last 30 days
        days_ago = random.randint(0, 30)
        expense_date = date.today() - timedelta(days=days_ago)
        
        db_expense = models.Expense(
            item_name=name,
            amount=amount,
            date=expense_date,
            category=category
        )
        db.add(db_expense)
    
    db.commit()
    print("Seed data created successfully!")

if __name__ == "__main__":
    seed()
