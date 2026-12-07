from datetime import datetime;
from exceptions import userNotFoundError;
from file_handler import get_file_path, read_user_profile;
from user import find_user_profile;


FILE="reports.txt"

def generate_monthly_report():
    print("Generating monthly report...")
    userid = input("Enter your user ID: ").strip().upper()
    month = input("Enter the month for the report (YYYY-MM): ").strip()

    try:
        find_user_profile(userid)
        selected_month = datetime.strptime(month, "%Y-%m").strftime("%Y-%m")
    except userNotFoundError as e:
        print(e)
        return
    except ValueError:
        print("Invalid month format. Please enter the month as YYYY-MM.")
        return

    income_records = read_user_profile("income.txt")
    expense_records = read_user_profile("expenses.txt")
    budget_records = read_user_profile("budget.txt")

    monthly_income = [
        record for record in income_records
        if record[0] == userid and record[4].startswith(selected_month)
    ]
    monthly_expenses = [
        record for record in expense_records
        if record[0] == userid and record[4].startswith(selected_month)
    ]
    monthly_budgets = [
        record for record in budget_records
        if record[0] == userid and record[1].startswith(selected_month)
    ]

    total_income = sum(float(record[2]) for record in monthly_income)
    total_expenses = sum(float(record[2]) for record in monthly_expenses)
    available_balance = total_income - total_expenses

    lines = [
        f"Monthly Financial Report - {selected_month}",
        f"User ID: {userid}",
        f"Total Income: {total_income:.2f}",
        f"Total Expenses: {total_expenses:.2f}",
        f"Available Balance: {available_balance:.2f}",
    ]

    if not monthly_income and not monthly_expenses:
        lines.append("No income or expense transactions found for this month.")

    if monthly_expenses:
        category_totals = {}
        for record in monthly_expenses:
            category = record[3]
            category_totals[category] = category_totals.get(category, 0) + float(record[2])

        highest_expense = max(monthly_expenses, key=lambda record: float(record[2]))
        lowest_expense = min(monthly_expenses, key=lambda record: float(record[2]))
        highest_category = max(category_totals, key=category_totals.get)

        lines.append("Expenses by Category:")
        lines.extend(
            f"  {category}: {amount:.2f}"
            for category, amount in sorted(category_totals.items())
        )
        lines.append(
            f"Highest Spending Category: {highest_category} "
            f"({category_totals[highest_category]:.2f})"
        )
        lines.append(
            f"Highest Expense: {highest_expense[3]} "
            f"({float(highest_expense[2]):.2f}) on {highest_expense[4]}"
        )
        lines.append(
            f"Lowest Expense: {lowest_expense[3]} "
            f"({float(lowest_expense[2]):.2f}) on {lowest_expense[4]}"
        )

    if monthly_budgets:
        budget_amount = float(monthly_budgets[-1][2])
        remaining_budget = budget_amount - total_expenses
        utilization = total_expenses / budget_amount * 100

        lines.extend([
            f"Monthly Budget: {budget_amount:.2f}",
            f"Remaining Budget: {remaining_budget:.2f}",
            f"Budget Utilization: {utilization:.2f}%",
        ])

        if total_expenses > budget_amount:
            lines.append("Alert: Expenses exceed the monthly budget.")
        elif utilization >= 80:
            lines.append("Warning: You have used 80% or more of your monthly budget.")
        else:
            lines.append("Status: You are within your monthly budget.")
    else:
        lines.append("No monthly budget set for this month.")

    report = "\n".join(lines)
    print(f"\n{report}")

    report_path = get_file_path(FILE)
    with open(report_path, "a", encoding="utf-8") as file:
        file.write(f"{report}\n\n")

    print(f"\nReport saved to {report_path}.")