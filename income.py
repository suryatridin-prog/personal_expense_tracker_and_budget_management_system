from datetime import datetime;
from user import find_user_profile;
from file_handler import append_record, read_user_profile;
from exceptions import userNotFoundError;

FILE="income.txt"

#adding a new income record
def add_income():
    print("Adding a new income record...")
    userid = input("Enter your user ID: ").upper()
    transaction_id=input("(example: INC001)Enter the transaction ID: ").upper()
    amount = input("Enter the income amount: ")
    source = input("(income source e.g., salary, bonus, gift, etc.)\nEnter the income source: ")
    date_now = input("Enter the date (YYYY-MM-DD): ")

    if not userid or not amount or not transaction_id or not source or not date_now:
        print("All fields are required. Please try again.")
        return

    try:
        record = read_user_profile(FILE)
        find_user_profile(userid)
        amount = float(amount)
        validate_date=datetime.strptime(date_now, "%Y-%m-%d").date()

        if amount <= 0:
            raise ValueError("Income amount must be a positive number.")

        if any(user[1] == transaction_id for user in record):
            print(f"Transaction ID '{transaction_id}' already exists. Please use a unique transaction ID.")
            return
        
    except ValueError:
        print("Invalid amount or date. Please enter valid values.")
        return
    except userNotFoundError as e:
        print(e)
        return

    append_record(FILE, userid, transaction_id, amount, source, validate_date)
    print(f"Income record for '{userid}' added successfully.")


#view all income records for a specific user
def view_all_income_records():
    print("Viewing all income records...")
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
    except Exception as e:
        print(f"An error occurred while viewing income records: {e}")
        return
