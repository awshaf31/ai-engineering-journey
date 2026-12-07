import pytest

from hours import total_hours
from shifts_report import summarise_shifts


# ---------- total_hours ----------

def test_total_hours_example_from_task():
    entries = [
    {"worker": "sam", "hours": "2.5"},
    {"worker": "sam", "hours": "1.5"},
    {"worker": "lee", "hours": "x"},
    ]
    assert total_hours(entries) == {"sam": 4.0}


def test_total_hours_adds_duplicates_and_keeps_other_workers():
    entries = [
    {"worker": "sam", "hours": "2.5"},
    {"worker": "sam", "hours": "1.5"},
    {"worker": "lee", "hours": "3.5"},
    ]
    assert total_hours(entries) == {"sam": 4, "lee": 3.5}


def test_total_hours_skips_bad_not_hour_missing_key_and_none():
    entries = [
        {"worker": "sam", "hours": "1.5"},
        {"worker": "lee", "hours": "x"},  # not a hour
        {"worker": "dan"},               # missing key
        {"worker": "sara", "hours": None},  # None
    ]
    assert total_hours(entries) == {"sam": 1.5}


def test_total_hours_empty_list_raises_value_error():
    with pytest.raises(ValueError, match="No entries"):
        total_hours([])


# ---------- summarise_shifts ----------

def test_summarise_shifts_valid_total_and_higest():
    rows = [
        {"worker": "Sam", "day": "Mon", "hours": "8"},
        {"worker": "Lee", "day": "Mon", "hours": "6.5"},
        {"worker": "Sam", "day": "Tue", "hours": "7.5"},
        {"worker": "Mia", "day": "Tue", "hours": "abc"},
        {"worker": "Lee", "day": "Wed",  "hours": ""},
        {"worker": "Mia", "day": "Wed", "hours": "9"},
        {"worker": "Raj", "day": "Thu", "hours": "4"},
    ]
    result = summarise_shifts(rows)
    assert result["valid"] == 5
    assert result["total"] == 35.0
    assert result["longest"] == {"worker": "Mia", "day": "Wed", "hours": 9.0}


def test_summarise_shifts_no_valid_hour_returns_none_values():
    rows = [
        {"worker": "Mia", "day": "Tue", "hours": "abc"},
        {"worker": "Lee", "day": "Wed",  "hours": ""},
    ]
    assert summarise_shifts(rows) == {"valid": 0, "total": None, "longest": None}