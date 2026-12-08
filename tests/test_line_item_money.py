"""Money in Budget stays in whole cents; no money math runs in float."""
from decimal import Decimal
from pathlib import Path

import pytest

from townlight_budget.line_item_analysis import (
    InvalidMoneyValue,
    analyze_line_items,
    cents_from_amount,
)


PACKAGE = Path(__file__).resolve().parents[1] / "townlight_budget"


def test_float_addition_input_gives_exactly_thirty_cents():
    # 0.1 + 0.2 is 0.30000000000000004 as a float; it must still be 30 cents.
    assert cents_from_amount(0.1 + 0.2) == 30

    [item] = analyze_line_items(
        [{"account": "A", "current_amount": 0.1 + 0.2, "prior_amount": 0}]
    )
    assert item.current_cents == 30
    assert item.prior_cents == 0
    assert item.variance_cents == 30


def test_variance_of_1000_10_and_999_99_is_eleven_cents():
    [item] = analyze_line_items(
        [{"account": "B", "current_amount": 1000.10, "prior_amount": 999.99}]
    )
    assert item.current_cents == 100010
    assert item.prior_cents == 99999
    assert item.variance_cents == 11
    assert item.variance == Decimal("0.11")


@pytest.mark.parametrize(
    "bad",
    [float("nan"), float("inf"), float("-inf"), Decimal("NaN"), Decimal("Infinity"), "NaN"],
)
def test_nan_and_infinity_are_rejected(bad):
    with pytest.raises(InvalidMoneyValue):
        cents_from_amount(bad, field="current_amount")


def test_nan_inside_line_items_is_rejected():
    with pytest.raises(InvalidMoneyValue):
        analyze_line_items([{"account": "C", "current_amount": float("nan"), "prior_amount": 0}])


def test_percent_change_is_correct_to_four_places():
    [item] = analyze_line_items(
        [{"account": "D", "current_amount": 10.00, "prior_amount": 3.00}]
    )
    assert item.variance_cents == 700
    assert round(item.percent_change, 4) == 233.3333


def test_output_keeps_old_field_names_with_exact_cents_values():
    [item] = analyze_line_items(
        [{"account": "E", "current_amount": "1000.10", "prior_amount": "999.99"}]
    )
    output = item.to_output()

    assert set(output) == {
        "account",
        "current_amount",
        "prior_amount",
        "variance",
        "percent_change",
        "review_note",
    }
    assert output["current_amount"] == "1000.10"
    assert output["prior_amount"] == "999.99"
    assert output["variance"] == "0.11"


def test_no_float_call_is_applied_to_a_money_field():
    money_tokens = ("current_amount", "prior_amount", "variance", "_cents", "amount")
    offenders = []
    for path in sorted(PACKAGE.glob("*.py")):
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if "float(" not in line:
                continue
            if any(token in line for token in money_tokens):
                offenders.append(f"{path.name}:{number}: {line.strip()}")
    assert offenders == []
