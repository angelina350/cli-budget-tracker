import csv
from pathlib import Path
import sys
from tabulate import tabulate


def view():
    amount_rows = input("How many recent entries would you like to view? (Enter a number or 'all'): ")
    if Path("data.csv").stat().st_size == 0:
        sys.exit("No data to display. Please add some entries first.")
        
    with open("data.csv") as file:
        reader = csv.DictReader(file)
        rows = list(reader)
        if amount_rows.lower() == "all":
            print(tabulate(rows, headers = "keys", tablefmt = "grid"))
        else:
            try:
                rows_shown = int(amount_rows)
                print(tabulate(rows[-rows_shown:], headers = "keys", tablefmt = "grid"))
            except ValueError:
                sys.exit("Invalid input. Please enter a number or 'all'.")


if __name__ == "__main__":
    view()