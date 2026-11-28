from decimal import Decimal, ROUND_HALF_UP


_CENTS = Decimal("0.01")


def estimate_listing(price: Decimal, gmp: Decimal, lot_size: int) -> dict[str, Decimal]:
    listing_price = (price + gmp).quantize(_CENTS, rounding=ROUND_HALF_UP)
    gain_per_share = (listing_price - price).quantize(_CENTS, rounding=ROUND_HALF_UP)
    gain_percent = ((gain_per_share / price) * Decimal("100")).quantize(
        _CENTS, rounding=ROUND_HALF_UP
    )
    profit_per_lot = (gain_per_share * lot_size).quantize(_CENTS, rounding=ROUND_HALF_UP)
    return {
        "estimated_listing_price": listing_price,
        "estimated_gain_per_share": gain_per_share,
        "estimated_gain_percent": gain_percent,
        "estimated_profit_per_lot": profit_per_lot,
    }
