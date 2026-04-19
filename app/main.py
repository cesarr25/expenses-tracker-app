from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware
from . import crud, models, schemas
from .database import engine, get_db
from datetime import datetime
from typing import List

from fastapi.staticfiles import StaticFiles
import os

# Create tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Cloud-Ready Expense Tracker")

# Mount static files if they exist (for unified production build)
if os.path.exists("static"):
    app.mount("/static", StaticFiles(directory="static"), name="static")
    # For a SPA, we might need more complex routing, but for now simple mount


# CORS Setup
frontend_url = os.getenv("FRONTEND_URL", "*")
origins = [frontend_url]
if frontend_url != "*":
    origins.append("http://localhost:5173") # Local dev

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/expenses/", response_model=schemas.Expense)
def create_expense(expense: schemas.ExpenseCreate, db: Session = Depends(get_db)):
    return crud.create_expense(db=db, expense=expense)

@app.put("/expenses/{expense_id}", response_model=schemas.Expense)
def update_expense(expense_id: int, expense: schemas.ExpenseCreate, db: Session = Depends(get_db)):
    db_expense = crud.update_expense(db, expense_id=expense_id, expense=expense)
    if db_expense is None:
        raise HTTPException(status_code=404, detail="Expense not found")
    return db_expense

@app.delete("/expenses/{expense_id}")
def delete_expense(expense_id: int, db: Session = Depends(get_db)):
    success = crud.delete_expense(db, expense_id=expense_id)
    if not success:
        raise HTTPException(status_code=404, detail="Expense not found")
    return {"message": "Expense deleted successfully"}

@app.get("/expenses/", response_model=List[schemas.Expense])
def read_expenses(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    expenses = crud.get_expenses(db, skip=skip, limit=limit)
    return expenses

@app.get("/reporting/monthly/", response_model=schemas.MonthlyReport)
def get_monthly_report(year: int = None, month: int = None, db: Session = Depends(get_db)):
    if year is None:
        year = datetime.now().year
    if month is None:
        month = datetime.now().month
    
    return crud.get_monthly_report(db, year=year, month=month)

@app.get("/")
def read_root():
    return {"message": "Cloud-Ready Expense Tracker API is running!"}
