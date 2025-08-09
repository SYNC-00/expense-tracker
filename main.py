from datetime import datetime
import csv
from colorama import Fore, Style, init
import os

init(autoreset=True) # nai use kare to color stuck rhat hmsha, agr manually reset nai kre to, imp hai use krna, if ur printing colored text
CSV_FILE = "expenses_tracker.csv"

expenses = []

if os.path.exists(CSV_FILE):
    file = open(CSV_FILE, mode="r", newline="")
    reader = csv.reader(file)
    next(reader, None) # Basically skips the header, agar rha to!!
    for row in reader:
        if len(row) == 4:
            category, amount, currency, date = row
            try:
                amount = float(amount)
                expenses.append({"category": category , "amount": amount, "curremcy": currency, "date": date})
            except ValueError:
                pass
            
    file.close()

print("📠 Welcome to Expense Tracker...")
while True:
    print(Fore.YELLOW + "\nMenu:")
    print(Fore.CYAN + "1. Add expense")
    print(Fore.CYAN + "2. View expenses")
    print(Fore.CYAN + "3. Show total")
    print(Fore.CYAN + "4. Exit")
    choice = input("Choose an option to proceed: ")

    if choice == "1":
        category = input("Enter category: ")

        while True:
            amount_with_currency = input(
                "Enter amount and currency: " ).strip()

            parts = amount_with_currency.split(maxsplit=1)
            if len(parts) < 2:
                print(Fore.RED + "❌ Please enter both amount and currency.")
                continue

            amount_str, currency = parts[0], parts[1]
            try:
                amount = float(amount_str)
                break
            except ValueError:
                print(Fore.RED + "❌ Amount must be a number.")

        user_date = input("Enter date(YY-MM-DD) or press enter for today: ")
        if user_date.strip() == "":
            date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        else:
            date = user_date
        
        fik = {"category": category , "amount": amount, "currency": currency, "date": date}
        expenses.append(fik)

        file = open(CSV_FILE, mode="a", newline="")
        writer = csv.writer(file)
        writer.writerow([category, amount, currency, date])
        file.close()

        print(Fore.GREEN  + "✅ Expense added successfully!")



    elif choice == "2":
        if not expenses:
            print(Fore.RED + "No expenses recorded!!!")

        else:
           for expense in expenses:
               print(
        Fore.GREEN + f"Date: {expense['date']}, " + Fore.MAGENTA + f"Category: {expense['category']}, "+ Fore.CYAN + f"Amount: {expense['amount']:.2f} {expense['currency']}")


    elif choice == "3":
        if not expenses:
            print(Fore.RED + "No expenses to calculate!!!")

        else:
            totals = {}
            for expense in expenses:
                curr = expense["currency"]
                totals[curr] = totals.get(curr, 0) + expense["amount"]

            print(Fore.CYAN + "Total Expenses by Currency:")
            for curr, total in totals.items():
                print(f"{total:.2f} {curr}")

    elif choice == "4":
        print("Exiting...")
        break
    else:
        print(Fore.RED + "❌ Invalid choice! Please select 1, 2, 3, or 4.")


    



