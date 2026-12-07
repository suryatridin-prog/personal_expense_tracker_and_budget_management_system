from datetime import datetime
from exceptions import InvalidBudgetError, userNotFoundError
from file_handler import append_budget_record, read_user_profile
from user import find_user_profile



FILE ="budget.txt"



def set_monthly_budget():
    print("Setting monthly budget...")
    userid = input("Enter your user ID: ").upper()
    try:
        find_user_profile(userid)

        budget_amount = float(input("Enter the monthly budget amount: "))
        year_month = input("Enter the month for the budget (YYYY-MM): ").strip()
        validate_year_month=datetime.strptime(year_month, "%Y-%m").strftime("%Y-%m")

        if budget_amount <= 0:
            raise InvalidBudgetError("Budget amount must be a positive number.")

        records = read_user_profile(FILE)
        if not records:
            print(f"No existing budget records found. Creating a new budget record for User ID '{userid}' for {validate_year_month}.")
        elif any(record[0] == userid and record[1] == validate_year_month for record in records):
            print(f"Budget for User ID '{userid}' for {validate_year_month} already exists.")
            return
        append_budget_record(FILE, userid, validate_year_month, budget_amount)

    except ValueError:
        print("Invalid budget amount or date format. Please enter valid values.")
        return
    except InvalidBudgetError as e:
        print(e)
        return
    except userNotFoundError as e:
        print(e)
        return

def view_budget_status():

    print("Viewing budget status...")
    userid = input("Enter your user ID: ").upper()
    try:
        find_user_profile(userid)
    except userNotFoundError as e:
        print(e)
        return

    year_month = input("Enter the month to view budget status (YYYY-MM): ").strip()
    validate_year_month=datetime.strptime(year_month, "%Y-%m").strftime("%Y-%m")

    records = read_user_profile(FILE)
    if not records:
        print(f"No budget records found for User ID '{userid}'.")
        return

    budget_record = next((record for record in records if record[0] == userid and record[1] == str(validate_year_month)), None)
    if not budget_record:
        print(f"No budget record found for User ID '{userid}' for {validate_year_month}.")
        return

    budget_amount = float(budget_record[2])
    income_records = read_user_profile("income.txt")
    expense_records = read_user_profile("expenses.txt")

    total_income = sum(float(record[2]) for record in income_records if record[0] == userid and record[4].startswith((validate_year_month)))
    total_expense = sum(float(record[2]) for record in expense_records if record[0] == userid and record[4].startswith((validate_year_month)))

    remaining_budget = budget_amount - total_expense

    print(f"Budget Status for User ID '{userid}' for {validate_year_month}:")
    print(f"Total Budget: {budget_amount}")
    print(f"Total Income: {total_income}")
    print(f"Total Expenses: {total_expense}")
    print(f"Remaining Budget: {remaining_budget}")
