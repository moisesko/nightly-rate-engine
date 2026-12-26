"""Suggests a nightly rate and says why, in plain words.

The order is: base rate, weekday, booking pace, days left, then floor and ceiling.
The floor comes last, so no rule before it can push the rate under it.
"""
from datetime import date

ROOMS = {"single": 6, "double": 10, "family": 4}
PLURAL = {"single": "singles", "double": "doubles", "family": "family rooms"}
BASE = {"single": 95, "double": 130, "family": 180}
FLOOR = {"single": 80, "double": 110, "family": 150}
CEILING = {"single": 130, "double": 180, "family": 220}
WEEKDAY = [("Monday", -8), ("Tuesday", -6), ("Wednesday", -3), ("Thursday", 0),
           ("Friday", 12), ("Saturday", 15), ("Sunday", -5)]
# Share of rooms usually sold this many days before arrival (invented).
USUAL = [(1, 0.80), (3, 0.70), (7, 0.55), (14, 0.40), (30, 0.20)]


def usual_share(days_left):
    for limit, share in USUAL:
        if days_left <= limit:
            return share
    return USUAL[-1][1]


def rate(room_type, night, sold, days_left):
    """Returns (rate in whole euros, list of reasons)."""
    total = ROOMS[room_type]
    if not 0 <= sold <= total or days_left < 0:
        raise ValueError(f"impossible input: {sold} of {total} sold, {days_left} days left")
    price = BASE[room_type]
    reasons = [f"base rate for a {room_type}: {price} euros"]

    def change(percent, why):
        nonlocal price
        if percent:
            price *= 1 + percent / 100
            reasons.append(f"{why}: {percent:+d}%")

    day, percent = WEEKDAY[date.fromisoformat(night).weekday()]
    change(percent, day)

    # Pace: how far sales are from what is usual at this distance, in points of occupancy.
    ahead = sold / total - usual_share(days_left)
    sales = f"{sold} of {total} {PLURAL[room_type]} sold"
    if ahead >= 0.25:
        change(15, f"{sales}, far ahead of usual")
    elif ahead >= 0.10:
        change(8, f"{sales}, ahead of usual")
    elif ahead <= -0.25:
        change(-10, f"{sales}, far behind usual")
    elif ahead <= -0.10:
        change(-5, f"{sales}, behind usual")

    # Close to arrival an empty room is about to be lost, unless sales are going well.
    if days_left <= 3 and ahead < 0:
        change(-7, f"{days_left} {'day' if days_left == 1 else 'days'} left and behind usual")

    price = round(price)
    if price < FLOOR[room_type]:
        price = FLOOR[room_type]
        reasons.append(f"held at the floor of {price} euros")
    if price > CEILING[room_type]:
        price = CEILING[room_type]
        reasons.append(f"held at the ceiling of {price} euros")
    return price, reasons
