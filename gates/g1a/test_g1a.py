import pytest

from scores import best_scores
from orders_report import summarise_orders


def test_best_scores_highest():
    entries = [
        {"student": "sam", "score": "70"},
        {"student": "sam", "score": "85.5"},
        {"student": "lee", "score": "91"},
        {"student": "lee", "score": "88"}
    ]
    result = best_scores(entries)
    assert result == {"sam": 85.5, "lee": 91.0}


def test_best_scores_invalid():
    entries = [
        {"student": "sam"},
        {"score": "50"},
        {"student": "john", "score": "x"},
        {"student": "tom", "score": None},
        {"student": "lee", "score": "88"}
    ]
    result = best_scores(entries)
    assert result == {"lee": 88.0}


def test_best_scores_empty():
    with pytest.raises(ValueError):
        best_scores([])


def test_summarise_orders_valid():
    rows = [
        {"item": "pen", "qty": "10", "price": "1.5"},
        {"item": "book", "qty": "2", "price": "12.0"},
        {"item": "lamp", "qty": "2", "price": "18.25"},
        {"item": "cup", "qty": "x", "price": "4.5"}
    ]
    result = summarise_orders(rows)
    assert result == {"valid": 3, "revenue": 75.5, "top": {
            "item": "lamp", "qty": 2, "price": 18.25}
            }
    assert type(result["top"]["qty"]) is int
    assert type(result["top"]["price"]) is float


def test_summarise_orders_no_valid():
    rows = [
        {"item": "cup", "qty": "x", "price": "4.5"},
        {"item": "ink", "qty": "3", "price": ""}
    ]
    result = summarise_orders(rows)
    assert result == {"valid": 0, "revenue": 0.0, "top": None}
