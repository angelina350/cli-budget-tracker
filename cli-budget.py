import csv
import sys

if sys.argv[1] == "add":
    with open("data.csv", "a", newline="") as file:
        writer = csv.DictWriter(file, fieldnames = ["Date", "Description", "Category", "Subcategory", "Type", "Amount"])
        writer.writeheader()
        Date = input("Enter the date (YYYY-MM-DD): ")
        Description = input("Enter the description: ")
        Category = input("Enter the category: ")
        Subcategory = input("Enter the subcategory: ")
        Type = input("Enter the type (income/expense): ")
        Amount = input("Enter the amount: ")
        writer.writerow({"Date": Date, "Description": Description, "Category": Category, "Subcategory": Subcategory, "Type": Type, "Amount": Amount})

