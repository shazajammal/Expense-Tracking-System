# Expense Management System 
This project is a full-stack expense tracking system that allows users to record, update, and analyze daily expenses.

The system provides a simple interface to:

Add or update expenses

Store expenses in a MySQL database

Analyze spending patterns using interactive charts

The backend is built using FastAPI, while the frontend dashboard is implemented using Streamlit.
## Project Structure:
- backend:consists of fastapi backend server code.
- frontend: consists of streamlit app code.
- tests: Consists of test cases for both backend and frontend
- requirements:List of all the python packages needed.
- read me: Consists of instructions and overview of the project.

## API Endpoints:

Get Expenses by Date

``GET /expenses/{expense_date}
``

Add or Update Expenses

``
POST /expenses/{expense_date}
``

Category Analytics

``POST /analytics
``

Monthly Analytics

``GET /month_analytics:
``
