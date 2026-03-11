import pytest
from backend import db_helper

def test_fetch_expenses_for_date():
    expenses=db_helper.fetch_expenses_for_date('2024-08-01')
    assert len(expenses) == 4
    assert expenses[0]['amount'] == 1227
def test_categorical_analysis():
    cat_analysis=db_helper.fetch_categorical_analysis('2024-08-01','2024-08-02')
    assert len(cat_analysis) == 5
    assert cat_analysis[0]['total'] == 130

def test_monthly_analysis():
    monthly_analysis=db_helper.fetch_monthly_analysis()
    assert len(monthly_analysis) == 2
    assert monthly_analysis[0]['month'] == 8