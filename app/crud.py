from sqlalchemy.orm import Session
from . import models, schemas
from sqlalchemy import func, extract
from datetime import date
from collections import defaultdict

def get_expense(db: Session, expense_id: int):
    return db.query(models.Expense).filter(models.Expense.id == expense_id).first()

def get_expenses(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Expense).order_by(models.Expense.date.desc()).offset(skip).limit(limit).all()

def create_expense(db: Session, expense: schemas.ExpenseCreate):
    db_expense = models.Expense(
        item_name=expense.item_name,
        amount=expense.amount,
        date=expense.date,
        category=expense.category.value # Store as string
    )
    db.add(db_expense)
    db.commit()
    db.refresh(db_expense)
    return db_expense

def update_expense(db: Session, expense_id: int, expense: schemas.ExpenseCreate):
    db_expense = db.query(models.Expense).filter(models.Expense.id == expense_id).first()
    if db_expense:
        db_expense.item_name = expense.item_name
        db_expense.amount = expense.amount
        db_expense.date = expense.date
        db_expense.category = expense.category.value
        db.commit()
        db.refresh(db_expense)
    return db_expense

def delete_expense(db: Session, expense_id: int):
    db_expense = db.query(models.Expense).filter(models.Expense.id == expense_id).first()
    if db_expense:
        db.delete(db_expense)
        db.commit()
        return True
    return False

def get_monthly_report(db: Session, year: int, month: int):
    # Filter expenses for the given year and month
    expenses = db.query(models.Expense).filter(
        extract('year', models.Expense.date) == year,
        extract('month', models.Expense.date) == month
    ).all()

    total_spending = sum(e.amount for e in expenses)
    category_breakdown = defaultdict(float)
    
    # Initialize all categories with 0.0
    for cat in models.ExpenseCategory:
        category_breakdown[cat.value] = 0.0

    for e in expenses:
        category_breakdown[e.category] += e.amount

    return {
        "month": f"{year}-{month:02d}",
        "total_spending": total_spending,
        "category_breakdown": dict(category_breakdown)
    }
