from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

expenses = []

class Expense(BaseModel):
    title: str
    amount: float

@app.get("/")
def home():
    return {"message": "FastAPI is running"}

@app.post("/expenses")
def add_expense(expense: Expense):
    if expense.amount <= 0:
        raise HTTPException(status_code=400, detail="Amount must be greater than 0")
    expenses.append(expense)
    return expense
