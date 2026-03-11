import streamlit as st
from datetime import date
import requests

API_URL='http://127.0.0.1:8000'
def add_update_tab():
    try:
        expense_date=st.date_input('enter a date',label_visibility='collapsed',value=date(2024,8,1))
        response=requests.get(f'{API_URL}/expenses/{expense_date}')
        response.raise_for_status()
        exisiting_expenses=response.json()
    except requests.exceptions.HTTPError as err:
        st.error(f'HTTP error occured {err}')
        exisiting_expenses=[]
    except Exception as err:
        st.error(f'Failed to retreive data {err}')
        exisiting_expenses=[]

    with st.form(key='expense_form'):
        col1,col2,col3=st.columns(3)
        with col1:
            st.subheader('Amount')
        with col2:
            st.subheader('Category')
        with col3:
            st.subheader('Notes')

        categories=['Rent','Shopping','Food','Other','Entertainment']
        expenses=[]
        for i in range(6):

            if i < len(exisiting_expenses):
                amount=exisiting_expenses[i]['amount']
                category=exisiting_expenses[i]['category']
                notes=exisiting_expenses[i]['notes']
            else:
                amount=0.0
                category='Rent'
                notes=''

            col1,col2,col3=st.columns(3)
            with col1:
                amount_input=st.number_input(label='amount',label_visibility='collapsed',value=amount,min_value=0.00,step=0.0,key=f'amount_{expense_date}_{i}')
            with col2:
                category_input=st.selectbox(label='category',label_visibility='collapsed',options=categories,index=categories.index(category),key=f'category_{expense_date}_{i}')
            with col3:
                notes_input=st.text_input(label='notes',label_visibility='collapsed',key=f'notes_{expense_date}_{i}',value=notes)
            expenses.append({'amount':amount_input,'category':category_input,'notes':notes_input})
        if st.form_submit_button():
            try:
                payload=[expense for expense in expenses if expense['amount'] > 0]
                response=requests.post(f'{API_URL}/expenses/{expense_date}',json=payload)
                response.raise_for_status()
            except requests.exceptions.HTTPError as err:
                st.error(f'HTTP error occured {err}')
            except Exception as err:
                st.error(f'Failed to post data {err}')

