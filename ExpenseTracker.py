from tabulate import tabulate
from collections import defaultdict
import json

expenses = []

def add_expense(expenses):
    try:
        suma = float(input("Type in the amount: "))
    except ValueError:
        print("Invalid number! Please try again...")
        return
    category = input("Type in the category of the expense: ")    
    result = input("Do you want to add a note?(y/n) ")
    if result == "y":
        description = input("Type here: ")
    else:
        description = "No data about this expense was provided"
    date = input("Type in the date you made this spending(YYYY-MM-DD): ")

    expense = {
        "amount" : suma,
        "category" : category,
        "note" : description,
        "date" : date
    }

    expenses.append(expense)
    print("Expense added successfully!")

def list_expenses(expenses):
    if not expenses:
        print("Nu exista cheltuieli")
        return
    print(tabulate(expenses, headers="keys", tablefmt="grid"))

def save_expenses(expenses):
    with open("expenses.json", "w") as file:
        json.dump(expenses, file, indent=4)
    print("Cheltuielile au fost salvate")

def load_expenses():
    try:
        with open("expenses.json") as file:
            expenses = json.load(file)
    except FileNotFoundError:
        expenses = []
    return expenses

def summary(expenses):
    categ_total = defaultdict(float)
    grand_total = 0
    for expense in expenses:     
        categ_total[expense["category"]] += expense["amount"]
        grand_total +=expense["amount"]
    print("\n ---Summary by Category --- ")
    for categ, total in categ_total.items():
        print("The total amount spent on " + str(categ) + " is " + str(total))
    print("The Grand total is: " + str(grand_total))

def show_menu():
    print("\nWhat do you want to do?")
    print("1) Add an expense")
    print("2) List all expenses")
    print("3) Show totals")
    print("4) Save and close")

    
expenses = load_expenses()
show_menu()
choice = input("Choose an option ")

while choice in ["1", "2", "3", "4"]:
    match choice:
        case "1":
            response = "y"
            while response == "y":
                add_expense(expenses)
                response = input("Do you want to add another expense?(y/n) ")
        case "2":
            list_expenses(expenses)
        case "3":
            summary(expenses)
        case "4":
            save_expenses(expenses)
            print("Your expenses list has been saved!")
            break
        case _:
            print("Invalid option. Please try again... ")
        
    show_menu()
    choice = input("Choose option: ")
