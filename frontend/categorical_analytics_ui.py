import streamlit as st
from datetime import date
import requests
import pandas as pd
API_URL='http://127.0.0.1:8000'

def categorical_analytics_tab():
    col1,col2=st.columns(2)
    with col1:
        start_date=st.date_input(label='start_date',value=date(2024,8,1))
    with col2:
        end_date=st.date_input(label='end_date',value=date(2024,8,2))

    if st.button('get_analytics'):
        try:
            payload={'start_date':start_date.strftime('%Y-%m-%d'),'end_date':end_date.strftime('%Y-%m-%d')}
            response=requests.post(f'{API_URL}/analytics',json=payload)
            response.raise_for_status()
            response=response.json()

        except requests.exceptions.HTTPError as err:
            st.error(f'HTTP error occured {err}')
        except Exception as err:
            st.error(f'Failed to post data {err}')

        data={'category':list(response.keys()),
              'total':[values['total'] for category,values in response.items()],
              'percentage':[values['percentage'] for category,values in response.items()]
              }
        df=pd.DataFrame(data)
        df_sorted=df.sort_values(by='percentage',ascending=False)
        df_sorted['total']=df_sorted['total'].map(lambda x: f"{x:.2f}")
        df_sorted['percentage']=df_sorted['percentage'].map(lambda x: f"{x:.2f}")


        st.subheader('Expense Breakdown by Category')

        st.bar_chart(df.set_index('category')['total'])
        st.table(df_sorted)