from user import create_user_profile,view_user_profile;
from income import add_income,view_all_income_records;
from expense import add_expense,view_all_expense_records;
from transaction import view_all_transactions,search_transaction, update_transaction,delete_transaction ;
from budget import set_monthly_budget, view_budget_status;
from expense_tracker import view_financial_summary;
from reports import generate_monthly_report;


#main menu for the personal expense tracker and budget system
def main():
    while True:
        print(f"{"="*50}\n  PERSONAL EXPENSE TRACKER & BUDGET SYSTEM\n{"="*50}")
        print("""
        1. Create User Profile
        2. View User Profile
        3. Add Income
        4. Add Expense
        5. View All Income Records
        6. View All Expense Records
        7. View All Transactions
        8. Search Transaction
        9. Update Transaction
        10. Delete Transaction
        11. Set Monthly Budget
        12. View Budget Status
        13. View Financial Summary
        14. Generate Monthly Report
        15. Exit""")

        choice = input("Enter your choice (1-15): ")

        if choice == "1":
            create_user_profile()
        elif choice == "2":
            view_user_profile()    
        elif choice == "3":
            add_income()    
        elif choice == "4":
            add_expense()
        elif choice == "5":
            view_all_income_records()  
        elif choice == "6":
            view_all_expense_records()
        elif choice == "7":
            view_all_transactions()
        elif choice == "8":
            search_transaction()
        elif choice == "9":
            update_transaction()    
        elif choice == "10":
            delete_transaction()
        elif choice == "11":
            set_monthly_budget()
        elif choice == "12":
            view_budget_status()
        elif choice == "13":
            view_financial_summary()
        elif choice == "14":
            generate_monthly_report()
        elif choice == "15":
            print("Exiting the program. Goodbye!")
            exit()
        else:
            print("Invalid choice. Please try again.")
            continue
        print(f"{"="*50}")

#program entry point
if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"An error occurred: {e}")