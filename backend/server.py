from fastapi import FastAPI,HTTPException
from datetime import date
from typing import List
import db_helper
from pydantic import BaseModel
app=FastAPI(title='Expense Management System')

class Expense(BaseModel):
    amount:float
    category:str
    notes:str
class DateRange(BaseModel):
    start_date:date
    end_date:date
@app.get('/expenses/{expense_date}',response_model=List[Expense])
def get_expenses(expense_date:date):
    expenses=db_helper.fetch_expenses_for_date(expense_date)
    if expenses is None:
        raise HTTPException(status_code=500,detail='The server encountered an error')
    return expenses

@app.post('/expenses/{expense_date}')
def add_update_expense(expense_date:date,expenses:List[Expense]):
    db_helper.delete_expenses(expense_date)
    for expense in expenses:
        db_helper.insert_expense(expense_date,expense.amount,expense.category,expense.notes)
    return {'msg':'Post is created successfully'}
@app.post('/analytics')
def get_categorical_analytics(date_range:DateRange):
    cat_analytics=db_helper.fetch_categorical_analysis(date_range.start_date,date_range.end_date)
    if cat_analytics is None:
        raise HTTPException(status_code=500,detail='The server encountered an error')
    total=sum([row['total'] for row in cat_analytics])

    breakdown_category={}
    for row in cat_analytics:
        breakdown_category[row['category']]={'total':row['total'],'percentage':(row['total']/total)*100}
    return breakdown_category

@app.get('/month_analytics')
def get_monthly_analytics():
    months_analytics=db_helper.fetch_monthly_analysis()
    if months_analytics is None:
        raise HTTPException(status_code=500,detail='The server encountered an error')
    breakdown_month={}
    for month in months_analytics:
        breakdown_month[month['month_name']]={'month':month['month'],'total':month['total']}
    return breakdown_month
