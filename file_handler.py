from pathlib import Path;

File_path = Path(__file__).parent / "data"
File_path.mkdir(exist_ok=True)

#get a file path in the "data" directory
def get_file_path(filename):
    return File_path / filename

#read user profile from file
def read_user_profile(filename):

    path = get_file_path(filename)
    try:
        with open(path, "r", encoding="utf-8") as file:
            
            return [
                line.strip().split("|")
                for line in file
                if line.strip()
            ]

    except FileNotFoundError:
        return []

def create_new_profile(filename, userid, name, email):

    path = get_file_path(filename)
    with open(path, "a", encoding="utf-8") as file:
        file.write(f"{userid}|{name}|{email}\n")

    print(f"User profile for '{userid}' created successfully.")
    return 

def append_record(filename, userid, transaction_id, amount, source, date):

    path = get_file_path(filename)
    with open(path, "a", encoding="utf-8") as file:
        file.write(f"{userid}|{transaction_id}|{amount}|{source}|{date}\n")

def rewrite_records(filename, records):
    path = get_file_path(filename)
    with open(path, "w", encoding="utf-8") as file:
        for record in records:
            file.write("|".join(map(str, record)) + "\n")

def append_budget_record(filename, userid, year_month, budget_amount):
    path = get_file_path(filename)
    with open(path, "a", encoding="utf-8") as file:
        file.write(f"{userid}|{year_month}|{budget_amount}\n")


