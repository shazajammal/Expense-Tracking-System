import mysql.connector
from contextlib import contextmanager
from logging_setup import setup_logger
import logging

logger=setup_logger('db_helper',logging.INFO,'my_logger.log')
@contextmanager
def get_cursor_db(commit=False):
    connection=mysql.connector.connect(
        host='localhost',
        user='root',
        password='root',
        database='expense_manager'
    )
    cursor=connection.cursor(dictionary=True)
    yield cursor
    if commit:
        connection.commit()
    cursor.close()
    connection.close()

def fetch_expenses_for_date(expense_date):
    logger.info(f'fetch expenses for date called with {expense_date}')
    with get_cursor_db() as cursor:
        cursor.execute('SELECT * FROM expense_manager.expenses where expense_date=%s',(expense_date,))
        expenses=cursor.fetchall()
        return expenses
def insert_expense(expense_date, amount, category, notes):
    logger.info(f'insert expense called with date {expense_date} amount {amount} category {category} notes {notes}')
    with get_cursor_db(commit=True) as cursor:
        cursor.execute('INSERT INTO expenses (expense_date, amount, category, notes) VALUES (%s,%s,%s,%s)',(expense_date, amount, category, notes))

def delete_expenses(expense_date):
    logger.info(f'delete expenses called with date: {expense_date}')
    with get_cursor_db(commit=True) as cursor:
        cursor.execute('DELETE FROM expenses where expense_date=%s;',(expense_date,))


def fetch_categorical_analysis(start_date,end_date):
    logger.info(f'fetch categorical analytics called with start_date {start_date} end_date {end_date}')
    with get_cursor_db() as cursor:
        cursor.execute('SELECT category,sum(amount) as total from expenses where expense_date between %s and %s  group by category;',(start_date,end_date))
        category_analysis=cursor.fetchall()
        return category_analysis
def fetch_monthly_analysis():
    logger.info(f'fetch monthly analytics')
    with get_cursor_db() as cursor:
        cursor.execute('SELECT month(expense_date) as month,monthname(expense_date) as month_name,sum(amount) as total from expenses group by month,month_name order by month;')
        monthly_analysis=cursor.fetchall()
        return monthly_analysis


