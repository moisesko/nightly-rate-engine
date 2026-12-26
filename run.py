"""Prints the suggested rate of each room type for the next 30 nights, with the reasons."""
import csv

from engine import ROOMS, rate
from make_data import BOOKS, TODAY, build


def main():
    if not BOOKS.exists():
        build()
    print(f"Rates suggested on {TODAY}")
    held = {"floor": 0, "ceiling": 0}
    with open(BOOKS) as file:
        for row in csv.DictReader(file):
            print(f"\n{row['night']}  ({row['days_left']} {'day' if row['days_left'] == '1' else 'days'} left)")
            for kind, total in ROOMS.items():
                if int(row[kind]) == total:
                    print(f"  {kind:<7} full")
                    continue
                price, reasons = rate(kind, row["night"], int(row[kind]), int(row["days_left"]))
                for limit in held:
                    held[limit] += f"at the {limit}" in reasons[-1]
                print(f"  {kind:<7}{price:4d} euros | {'; '.join(reasons[1:]) or 'base rate, nothing changed it'}")
    print(f"\nHeld at the floor: {held['floor']}. Held at the ceiling: {held['ceiling']}.")


if __name__ == "__main__":
    main()
