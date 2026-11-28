from decimal import Decimal

from app.prediction.listing import estimate_listing


def test_required_listing_fixture() -> None:
    result = estimate_listing(Decimal("500"), Decimal("80"), 30)

    assert result == {
        "estimated_listing_price": Decimal("580.00"),
        "estimated_gain_per_share": Decimal("80.00"),
        "estimated_gain_percent": Decimal("16.00"),
        "estimated_profit_per_lot": Decimal("2400.00"),
    }
