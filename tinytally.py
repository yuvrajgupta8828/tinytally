#!/usr/bin/env python3
"""TinyTally: a simple local expense notebook. Uses only Python's standard library."""
import csv
from datetime import date
from pathlib import Path

FILE = Path(__file__).with_name("tinytally.csv")
FIELDS = ["date", "category", "description", "amount"]


def entries():
    if not FILE.exists():
        return []
    with FILE.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def add():
    category = input("Category: ").strip() or "Other"
    description = input("Description: ").strip() or "No description"
    try:
        amount = float(input("Amount (₹): "))
        if amount <= 0:
            raise ValueError
    except ValueError:
        print("Please enter an amount greater than zero.")
        return
    first = not FILE.exists()
    with FILE.open("a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        if first:
            writer.writeheader()
        writer.writerow({"date": date.today().isoformat(), "category": category,
                         "description": description, "amount": f"{amount:.2f}"})
    print("Saved.")


def show():
    data = entries()
    if not data:
        print("No entries yet.")
        return
    for item in data[-20:]:
        print(f"{item['date']} | {item['category']} | ₹{float(item['amount']):.2f} | {item['description']}")


def summary():
    totals = {}
    for item in entries():
        totals[item["category"]] = totals.get(item["category"], 0) + float(item["amount"])
    if not totals:
        print("No entries to summarize.")
        return
    for category, amount in sorted(totals.items()):
        print(f"{category:<18} ₹{amount:,.2f}")
    print("-" * 30)
    print(f"{'TOTAL':<18} ₹{sum(totals.values()):,.2f}")


def main():
    while True:
        print("\n=== TinyTally ===\n1 Add entry\n2 View recent entries\n3 Category summary\n0 Exit")
        choice = input("Choose: ").strip()
        if choice == "1":
            add()
        elif choice == "2":
            show()
        elif choice == "3":
            summary()
        elif choice == "0":
            print("Saved locally. Bye!")
            break
        else:
            print("Choose 0, 1, 2, or 3.")


if __name__ == "__main__":
    main()
