import json
import os
from datetime import datetime

FILE_NAME = "birthdays.json"


def load_birthdays():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return {}


def save_birthdays(data):
    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)


birthdays = load_birthdays()

while True:
    print("\n===== Birthday Reminder =====")
    print("1. Add Birthday")
    print("2. View Birthdays")
    print("3. Check Upcoming Birthdays")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Name: ")
        birthday = input("Birthday (YYYY-MM-DD): ")

        birthdays[name] = birthday
        save_birthdays(birthdays)

        print("Birthday saved successfully!")

    elif choice == "2":
        if not birthdays:
            print("No birthdays saved.")
        else:
            print("\nSaved Birthdays:\n")
            for name, birthday in birthdays.items():
                print(f"{name} : {birthday}")

    elif choice == "3":
        if not birthdays:
            print("No birthdays found.")
            continue

        today = datetime.today()

        print("\nUpcoming Birthdays:\n")

        for name, birthday in birthdays.items():
            birth_date = datetime.strptime(birthday, "%Y-%m-%d")

            next_birthday = birth_date.replace(year=today.year)

            if next_birthday < today:
                next_birthday = next_birthday.replace(year=today.year + 1)

            days_left = (next_birthday - today).days

            print(f"{name} - {days_left} day(s) remaining")

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice.")