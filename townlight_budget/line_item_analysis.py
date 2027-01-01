"""Line-item comparison helpers.

Money is held as whole cents (``int``) everywhere inside Budget. Amounts that
arrive as dollars are parsed with :class:`decimal.Decimal` built from the text
form of the input and rounded to cents once with
:func:`townlight_core.money.Money.from_decimal`. No money math happens in
``float``. ``percent_change`` stays a ``float`` because it is a ratio, not an
amount, and is computed from the integer cents.
"""
from dataclasses import dataclass
from decimal import Decimal, InvalidOperation

from townlight_core.money import Money


class InvalidMoneyValue(ValueError):
    """Raised when a money input is not a finite decimal amount."""


_MAX_ABS_AMOUNT = Decimal("999999999999999.99")
_MAX_ABS_VARIANCE_AMOUNT = _MAX_ABS_AMOUNT * 2


def cents_from_amount(
    value: object,
    *,
    field: str = "amount",
    max_amount: Decimal = _MAX_ABS_AMOUNT,
) -> int:
    """Return whole cents for a dollar amount, without any float math.

    Accepts an existing :class:`Money`, integer cents-free dollars as ``int``,
    a ``Decimal``, a decimal ``str``, or a JSON number that arrived as
    ``float`` (parsed via ``Decimal(str(value))`` so binary error never leaks
    into the result). ``NaN``, infinity, non-numeric values, and amounts
    exceeding ``max_amount`` are rejected.
    """
    if isinstance(value, Money):
        return value.cents

    if isinstance(value, bool):
        raise InvalidMoneyValue(f"{field} must be a number or decimal string, not bool")

    if isinstance(value, int):
        if Decimal(value).copy_abs() > max_amount:
            raise InvalidMoneyValue(
                f"{field} exceeds maximum supported amount ({max_amount}): {value!r}"
            )
        return value * 100

    if isinstance(value, float):
        if value != value or value in (float("inf"), float("-inf")):
            raise InvalidMoneyValue(f"{field} must be a finite amount, got {value!r}")
        decimal_value = Decimal(str(value))
    elif isinstance(value, Decimal):
        decimal_value = value
    elif isinstance(value, str):
        text = value.strip()
        if not text:
            raise InvalidMoneyValue(f"{field} must not be blank")
        try:
            decimal_value = Decimal(text)
        except InvalidOperation as exc:
            raise InvalidMoneyValue(f"{field} is not a valid decimal amount: {value!r}") from exc
    else:
        raise InvalidMoneyValue(
            f"{field} must be a number or decimal string, not {type(value).__name__}"
        )

    if not decimal_value.is_finite():
        raise InvalidMoneyValue(f"{field} must be a finite amount, got {value!r}")

    try:
        if decimal_value.copy_abs() > max_amount:
            raise InvalidMoneyValue(
                f"{field} exceeds maximum supported amount ({max_amount}): {value!r}"
            )
        return Money.from_decimal(decimal_value).cents
    except InvalidMoneyValue:
        raise
    except (InvalidOperation, ArithmeticError, OverflowError, ValueError) as exc:
        raise InvalidMoneyValue(f"{field} is not a valid decimal amount: {value!r}") from exc


def cents_to_decimal_string(cents: int) -> str:
    """Render cents as an exact two-place decimal string."""
    return str(Money.from_cents(cents).to_decimal())


@dataclass(frozen=True)
class LineItemVariance:
    """One line item's variance, with money kept in integer cents."""

    account: str
    current_cents: int
    prior_cents: int
    variance_cents: int
    percent_change: float
    review_note: str

    # Old field names are kept for callers, built from the exact cents.
    @property
    def current_amount(self) -> Decimal:
        return Money.from_cents(self.current_cents).to_decimal()

    @property
    def prior_amount(self) -> Decimal:
        return Money.from_cents(self.prior_cents).to_decimal()

    @property
    def variance(self) -> Decimal:
        return Money.from_cents(self.variance_cents).to_decimal()

    def to_output(self) -> dict[str, object]:
        """Wire shape: old field names, money as exact Decimal strings."""
        return {
            "account": self.account,
            "current_amount": cents_to_decimal_string(self.current_cents),
            "prior_amount": cents_to_decimal_string(self.prior_cents),
            "variance": cents_to_decimal_string(self.variance_cents),
            "percent_change": self.percent_change,
            "review_note": self.review_note,
        }


def analyze_line_items(items: list[dict[str, object]]) -> list[LineItemVariance]:
    results = []
    for item in items:
        current_cents = cents_from_amount(
            item.get("current_amount", 0), field="current_amount"
        )
        prior_cents = cents_from_amount(item.get("prior_amount", 0), field="prior_amount")
        variance_cents = current_cents - prior_cents
        if prior_cents == 0:
            pct = 0.0
        else:
            ratio = Decimal(variance_cents) / Decimal(prior_cents) * 100
            pct = float(ratio)
        note = (
            "Finance review required for material variance."
            if abs(pct) >= 10 or abs(variance_cents) >= 5_000_000
            else "Routine variance; finance review still required before publication."
        )
        results.append(
            LineItemVariance(
                str(item.get("account", "account")),
                current_cents,
                prior_cents,
                variance_cents,
                pct,
                note,
            )
        )
    return results
