import csv
import sys
from pathlib import Path
from tabulate import tabulate
from add import add
from view import view
from report import report

file_path = Path("data.csv").exists()

valid_commands = ["add", "view", "report", "remove"]
if len(sys.argv) < 2:
    sys.exit("Please enter command: add, view, or report")
if len(sys.argv) > 2: 
    sys.exit("Too many arguments. Please enter only one command: add, view, or report")
if sys.argv[1] not in valid_commands:
    sys.exit("Invalid command. Please enter: add, view, or report")



if sys.argv[1] == "add":
    add()

if sys.argv[1] == "view":
    view()

if sys.argv[1] == "report":
    report()


