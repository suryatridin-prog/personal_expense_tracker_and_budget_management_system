from file_handler import read_user_profile, create_new_profile
from exceptions import userNotFoundError
import re

FILE="user.txt"

#creating a new user profile
def create_user_profile():
    print("Creating a new user profile...")
    userid = input("Enter your user ID: ").upper()
    name = input("Enter your name: ")
    email = input("Enter your email: ")

    verify_mail = re.match(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$', email)
    
    if not userid or not name or not email:
        print("All fields are required. Please try again.")
        return
    if not verify_mail:
        print("Invalid email format. Please try again.")
        return

    record = read_user_profile(FILE)
    
    if any(user[0] == userid for user in record):
        print(f"User ID '{userid}' already exists. Please choose a different user ID.")
        return
    else:
        create_new_profile(FILE, userid, name, email)

def view_user_profile():
    print("Viewing user profile...")
    userid = input("Enter your user ID: ").upper()

    record = read_user_profile(FILE)

    for user in record:
        if user[0] == userid:
            print(f"User ID: {user[0]}")
            print(f"Name: {user[1]}")
            print(f"Email: {user[2]}")
            return

    print(f"No profile found for User ID '{userid}'.")

def find_user_profile(userid):
    record = read_user_profile(FILE)
    for user in record:
        if user[0] == userid:
            return user
    raise userNotFoundError(f"User ID '{userid}' not found.")