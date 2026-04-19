from pydantic import BaseModel
from datetime import date
from .models import ExpenseCategory
from typing import Dict

class ExpenseBase(BaseModel):
    item_name: str
    amount: float
    date: date
    category: ExpenseCategory

class ExpenseCreate(ExpenseBase):
    pass

class Expense(ExpenseBase):
    id: int

    class Config:
        from_attributes = True

class CategoryReport(BaseModel):
    category: str
    total_amount: float

class MonthlyReport(BaseModel):
    month: str
    total_spending: float
    category_breakdown: Dict[str, float]
