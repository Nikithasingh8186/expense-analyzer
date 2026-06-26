import os
import sys

sys.path.insert(0, os.path.dirname(__file__))

from app import analyze_expenses


def test_analyze_expenses_returns_totals_and_highest_category():
    expenses = [
        {"name": "Groceries", "amount": 45.5, "category": "Food"},
        {"name": "Train ticket", "amount": 20.0, "category": "Travel"},
        {"name": "Lunch", "amount": 15.0, "category": "Food"},
    ]

    summary = analyze_expenses(expenses)

    assert summary["total"] == 80.5
    assert summary["category_totals"]["Food"] == 60.5
    assert summary["category_totals"]["Travel"] == 20.0
    assert summary["highest_category"] == "Food"
