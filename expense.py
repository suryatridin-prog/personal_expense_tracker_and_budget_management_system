
from datetime import datetime
from user import find_user_profile
from file_handler import append_record, read_user_profile
from exceptions import userNotFoundError

FILE="expenses.txt"

#adding a new expense record
def add_expense():
    print("Adding a new expense record...")
    userid = input("Enter your user ID: ").upper()
    transaction_id=input("(example: EXP001)Enter the transaction ID: ").upper()
    amount = input("Enter the expense amount: ")
    source = input("(expense source e.g., rent, groceries, food, etc.)\nEnter the expense source: ")
    date_now = input("Enter the date (YYYY-MM-DD): ")

    if not userid or not amount or not transaction_id or not source or not date_now:
        print("All fields are required. Please try again.")
        return

    try:
        amount = float(amount)
        validate_date=datetime.strptime(date_now, "%Y-%m-%d").date()
        find_user_profile(userid)
        record = read_user_profile(FILE)

        if amount <= 0:
            raise ValueError("Expense amount must be a positive number.")

        if any(user[1] == transaction_id for user in record):
            print(f"Transaction ID '{transaction_id}' already exists. Please use a unique transaction ID.")
            return

    except userNotFoundError as e:
        print(e)
        return
    except ValueError:
        print("Invalid amount or date. Please enter valid values.")
        return

    append_record(FILE, userid, transaction_id, amount, source, validate_date)

    print(f"Expense record for '{userid}' added successfully.")

#view all expense records for a specific user
def view_all_expense_records():
    print("Viewing all expense records...")
    userid = input("Enter your user ID: ").upper()

    try:
        find_user_profile(userid)
        record = read_user_profile(FILE)

        for user in record:
            if user[0] == userid:
                print(f"User ID: {user[0]}")
                print(f"Transaction ID: {user[1]}")
                print(f"Amount: {user[2]}")
                print(f"Source: {user[3]}")
                print(f"Date: {user[4]}")
                return

    except userNotFoundError as e:
        print(e)
        return
      