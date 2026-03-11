import streamlit as st
from datetime import date
import requests
import pandas as pd

API_URL='http://127.0.0.1:8000'

def monthly_analytics_tab():
    try:
        response = requests.get(f'{API_URL}/month_analytics')
        response.raise_for_status()
        response = response.json()
    except requests.exceptions.HTTPError as err:
        st.error(f'HTTP error occured {err}')
    except Exception as err:
        st.error(f'Failed to post data {err}')

    data={'month':[values['month'] for month,values in response.items()],
          'month_name':list(response.keys()),
          'total':[values['total'] for month,values in response.items()]
          }
    df=pd.DataFrame(data)
    df=df.set_index('month')
    df_sorted=df.sort_values('total',ascending=False)
    df_sorted['total']=df_sorted['total'].map(lambda x: f"{x:.2f}")

    st.subheader('Expense Breakdown by Months')
    st.bar_chart(df.set_index('month_name')['total'])
    st.table(df_sorted)