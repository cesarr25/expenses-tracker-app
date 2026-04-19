from sqlalchemy import Column, Integer, String, Float, Date
from .database import Base
import enum

class ExpenseCategory(str, enum.Enum):
    FOOD = "Food"
    RENT = "Rent"
    ENTERTAINMENT = "Entertainment"
    PERSONAL_ITEMS = "Personal Items"
    FUEL = "Fuel"
    GROCERIES = "Groceries"
    SUBSCRIPTIONS = "Subscriptions"
    UTILITIES = "Utilities"

class Expense(Base):
    __tablename__ = "expenses"

    id = Column(Integer, primary_key=True, index=True)
    item_name = Column(String, index=True)
    amount = Column(Float)
    date = Column(Date)
    category = Column(String)
