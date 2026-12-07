import pytest

from p3_totals import total


def test_total_list_raises_value_error() -> None:
    with pytest.raises(ValueError, match="No items"):
        total([])