import csv
from pathlib import Path


def add():
    try:
        with open("data.csv", "a", newline="") as file:
            writer = csv.DictWriter(file, fieldnames = ["Date", "Description", "Category", "Subcategory", "Type", "Amount"])
            if Path("data.csv").stat().st_size == 0:
                writer.writeheader()

            Date = input("Enter the date (YYYY-MM-DD): ")
            Description = input("Enter the description: ")
            Category = input("Enter the category: ")
            Subcategory = input("Enter the subcategory: ")
            Type = input("Enter the type (income/expense): ")
            Amount = input("Enter the amount: ")
            writer.writerow({"Date": Date, "Description": Description, "Category": Category, "Subcategory": Subcategory, "Type": Type, "Amount": f"${Amount}"})
    except FileNotFoundError:
        print("File not found.")


if __name__ == "__main__":
    add()