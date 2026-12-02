import pytest


from orders_report import split_rows, summarise, get_path, save_rows, load_rows


def test_split_rows_fake_rows() -> None:
    rows = [{"order_id": "1", "customer": "Ana", "item": "pen", "quantity": "2", "price": "10.0"},
    {"order_id": "2", "customer": "Ben", "item": "bag", "quantity": "1", "price": "3200.0"},
    {"order_id": "3", "customer": "Cara", "item": "nokebook", "quantity": "2", "price": "abc"}]
    good, bad = split_rows(rows)
    assert len(good) == 2
    assert len(bad) == 1


def test_split_rows_empty_quantity_is_bad() -> None:
    rows = [{"order_id": "1", "customer": "Roy", "item": "pen", "quantity": "", "price": "10.0"}]
    good, bad = split_rows(rows)
    assert good == []
    assert bad == rows


def test_split_rows_missing_key() -> None:
    rows = [{"order_id": "1", "customer": "Ren", "item": "notebook", "price": "3200.0"}]
    good, bad = split_rows(rows)
    assert good == []
    assert bad == rows


def test_split_rows_none_quantity() -> None:
    rows = [{"order_id": "1", "customer": "Ren", "item": "notebook", "quantity": None, "price": "3200.0"}]
    good, bad = split_rows(rows)
    assert good == []
    assert bad == rows


def test_split_rows_int_quantity_float_price_are_good() -> None:
    rows = [{"order_id": "1", "customer": "Ren", "item": "pen", "quantity": "4", "price": "10.0"}]
    good, bad = split_rows(rows)
    assert good[0]["quantity"] == 4
    assert isinstance(good[0]["quantity"], int)
    assert good[0]["price"] == 10.0
    assert isinstance(good[0]["price"], float)
    assert bad == []


def test_summarise_fake_good_rows_total_revenue() -> None:
    good = [{"order_id": "1", "customer": "Ana", "item": "pen", "quantity": 4, "price": 10.0},
            {"order_id": "2", "customer": "Ben", "item": "notebook", "quantity": 2, "price": 3200.0}]
    summary = summarise(good)
    assert summary["revenue"] == 6440.0


def test_summarise_fake_good_rows_revenue_by_customer() -> None:
    good = [{"order_id": "1", "customer": "Ana", "item": "pen", "quantity": 4, "price": 10.0},
            {"order_id": "2", "customer": "Ana", "item": "notebook", "quantity": 2, "price": 3200.0}]
    summary = summarise(good)
    assert summary["by_customer"] == {"Ana": 6440.0}


def test_get_path_good_case() -> None:
    assert get_path(["orders_report.py", "orders.csv"]) == "orders.csv"


def test_get_path_too_few_arguments_raises_value_error() -> None:
    with pytest.raises(ValueError, match="Too few"):
        get_path(["orders_report.py"])


def test_get_path_too_many_arguments_raises_value_error() -> None:
    with pytest.raises(ValueError, match="Too many"):
        get_path(["orders_report.py", "orders.csv", "bad_rows.csv"])


def test_save_then_load_gives_same_rows(tmp_path) -> None:
    path = str(tmp_path / "out.csv")
    rows = [{"order_id": "1", "customer": "Ana"}]
    save_rows(path, rows, ["order_id", "customer"])
    assert load_rows(path) == rows