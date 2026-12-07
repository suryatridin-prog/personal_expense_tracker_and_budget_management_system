from datetime import datetime;
from exceptions import userNotFoundError
from file_handler import rewrite_records
from user import find_user_profile, read_user_profile


def read_records():
    income_records = read_user_profile("income.txt")
    expense_records = read_user_profile("expenses.txt")

    return income_records, expense_records

def view_all_transactions():
    try:
        print("Viewing all transactions...")
        userid = input("Enter your user ID: ").upper()

        income_records, expense_records = read_records()

        user_income = [record for record in income_records if record[0] == userid]
        user_expense = [record for record in expense_records if record[0] == userid]

        if not user_income and not user_expense:
            raise userNotFoundError(f"No transactions found for User ID '{userid}'.")

        print(f"Transactions for User ID '{userid}':")
        print("Income Records:")
        for record in user_income:
            print(f"Transaction ID: {record[1]}, Amount: {record[2]}, Source: {record[3]}, Date: {record[4]}\n")

        print("\nExpense Records:")
        for record in user_expense:
            print(f"Transaction ID: {record[1]}, Amount: {record[2]}, Source: {record[3]}, Date: {record[4]}\n")

    except userNotFoundError as e:
        print(e)
        return


def search_transaction():
    try:
        print("Searching for a transaction...")
        userid = input("Enter your user ID: ").upper()
        transaction_id = input("Enter the transaction ID: ").upper()

        find_user_profile(userid)
        

        income_records, expense_records = read_records()

        user_income = [record for record in income_records if record[0] == userid and record[1] == transaction_id]
        user_expense = [record for record in expense_records if record[0] == userid and record[1] == transaction_id]

        if not user_income and not user_expense:
            print(f"No transaction found for User ID '{userid}' with Transaction ID '{transaction_id}'.")
            return
        print(f"\nTransaction details for User ID '{userid}' and Transaction ID '{transaction_id}':")
        if user_income:
            record = user_income[0]
            print(f"Type: Income, Amount: {record[2]}, Source: {record[3]}, Date: {record[4]}")
        if user_expense:
            record = user_expense[0]
            print(f"Type: Expense, Amount: {record[2]}, Source: {record[3]}, Date: {record[4]}")
    except userNotFoundError as e:
        print(e)
        return


def update_transaction():
    try:
        print("Updating a transaction...")
        userid = input("Enter your user ID: ").upper()
        transaction_id = input("Enter the transaction ID: ").upper()

        user = find_user_profile(userid)
        if not user:
            raise userNotFoundError(f"User ID '{userid}' not found.")

        income_records, expense_records = read_records()

        user_income = [record for record in income_records if record[0] == userid and record[1] == transaction_id]
        user_expense = [record for record in expense_records if record[0] == userid and record[1] == transaction_id]

        if not user_income and not user_expense:
            print(f"No transaction found for User ID '{userid}' with Transaction ID '{transaction_id}'.")
            return

        new_amount = float(input("Enter the new amount: "))
        new_source = input("Enter the new source: ")
        new_date = input("Enter the new date (YYYY-MM-DD): ")
        validate_date=datetime.strptime(new_date, "%Y-%m-%d").date()

        if user_income:
            new_user_income = [record for record in income_records if record not in user_income]
            new_user_income.append([userid, transaction_id, new_amount, new_source, validate_date])
            rewrite_records("income.txt", new_user_income)
            print(f"Income transaction '{transaction_id}' for User ID '{userid}' updated successfully.")

        if user_expense:
            new_user_expense = [record for record in expense_records if record not in user_expense]
            new_user_expense.append([userid, transaction_id, new_amount, new_source, validate_date])
            rewrite_records("expenses.txt", new_user_expense)
            print(f"Expense transaction '{transaction_id}' for User ID '{userid}' updated successfully.")

    except ValueError:
        print("Invalid amount or date. Please enter valid values.")
        return
    except userNotFoundError as e:
        print(e)
        return
    

def delete_transaction():
    try:
        print("Deleting a transaction...")
        userid = input("Enter your user ID: ").upper()
        transaction_id = input("Enter the transaction ID: ").upper()

        user = find_user_profile(userid)
        if not user:
            raise userNotFoundError(f"User ID '{userid}' not found.")

        income_records, expense_records = read_records()

        user_income = [record for record in income_records if record[0] == userid and record[1] == transaction_id]
        user_expense = [record for record in expense_records if record[0] == userid and record[1] == transaction_id]

        if not user_income and not user_expense:
            print(f"No transaction found for User ID '{userid}' with Transaction ID '{transaction_id}'.")
            return

        
        if user_income:
            new_user_income = [record for record in income_records if record not in user_income]
            rewrite_records("income.txt", new_user_income)
            print(f"Income transaction '{transaction_id}' for User ID '{userid}' updated successfully.")

        if user_expense:
            new_user_expense = [record for record in expense_records if record not in user_expense]
            rewrite_records("expenses.txt", new_user_expense)
            print(f"Expense transaction '{transaction_id}' for User ID '{userid}' updated successfully.")

    except userNotFoundError as e:
        print(e)
        return    