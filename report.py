import csv
import sys
from tabulate import tabulate

def report():
    net = {"income": 0.0, "expense": 0.0, "net": 0.0}

    report_type = input("Would you like to see a monthly, yearly or all? (Enter 'monthly', 'yearly', or 'all')").strip()
    if report_type.lower() not in ["monthly", "yearly", "all"]:
        sys.exit("Invalid input. Please enter 'monthly' or 'yearly'.")


    if report_type.lower() == "monthly":
        year, month = input("Enter the month to generate the report for (YYYY-MM): ").split("-")
        with open("data.csv") as file:
            reader = csv.DictReader(file)

            total_spent = float(0)
            category_report = {}
            for row in reader:
                if row["Date"].startswith(f"{year}-{month}"):
                    amount = float(row["Amount"].replace("$", "").strip())
                    i_or_e = row["Type"]
                    category = row["Category"]

            # for monthly net expenses
                    if i_or_e.lower() in net:
                        net[i_or_e.lower()] = net[i_or_e.lower()] + amount
                        net["net"] = (f"${net["income"] - net["expense"]}")

            # for monthly category breakdown
                    if i_or_e.lower().strip() == "expense":
                        total_spent = total_spent + amount
                        category_report[category] = category_report.get(category, 0) + amount

            category_rows = [
            {"Category": cat, "Total Spent": f"${total:.2f}"}
            for cat, total in category_report.items()
        ]
                
                    
            print(tabulate([net], headers = "keys", tablefmt = "grid"))
            print(tabulate(category_rows, headers = "keys", tablefmt = "grid"))
                





   
    


if __name__ == "__main__":
    report()
