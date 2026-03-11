import streamlit as st
from datetime import date
from add_update_ui import add_update_tab
from categorical_analytics_ui import categorical_analytics_tab
from monthly_analytics_ui import monthly_analytics_tab

st.title('Expense Management System')
tab1,tab2,tab3=st.tabs(['add/update','categorical_analytics','monthly_analytics'])


with tab1:
    add_update_tab()
with tab2:
    categorical_analytics_tab()
with tab3:
    monthly_analytics_tab()
