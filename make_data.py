"""Creates on_the_books.csv: rooms already sold for each of the next 30 nights of a made-up hotel."""
import csv
import random
from datetime import date, timedelta
from pathlib import Path

from engine import ROOMS, usual_share

BOOKS = Path(__file__).with_name("on_the_books.csv")
TODAY = date(2026, 5, 4)  # fixed, so the run can be repeated


def build(path=BOOKS, seed=3):
    rnd = random.Random(seed)
    with open(path, "w", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(["night", "days_left"] + list(ROOMS))
        for days_left in range(1, 31):
            night = TODAY + timedelta(days=days_left)
            mood = rnd.gauss(0, 0.2)  # some nights are booking faster than usual, others slower
            sold = [min(n, max(0, round(n * (usual_share(days_left) + mood + rnd.gauss(0, 0.1)))))
                    for n in ROOMS.values()]
            writer.writerow([night.isoformat(), days_left] + sold)


if __name__ == "__main__":
    build()
    print("on_the_books.csv created")
