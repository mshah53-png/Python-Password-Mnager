import json
import os
import getpass

FILE = "passwords.json"


def load_passwords():
    if not os.path.exists(FILE):
        return {}
    with open(FILE, "r") as f:
        return json.load(f)


def save_passwords(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)


def main():
    passwords = load_passwords()

    while True:
        print("\n1. Add password")
        print("2. View password")
        print("3. Exit")

        choice = input("Choose: ")

        if choice == "1":
            site = input("Website: ")
            username = input("Username: ")
            password = input("Password: ")
            passwords[site] = {
                "username": username,
                "password": password
            }
            save_passwords(passwords)
            print("Saved ✅")

        elif choice == "2":
            site = input("Website: ")
            if site in passwords:
                print("Username:", passwords[site]["username"])
                print("Password:", passwords[site]["password"])
            else:
                print("Not found ❌")

        elif choice == "3":
            print("Goodbye 👋")
            break

        else:
            print("Invalid option")


if __name__ == "__main__":
    main()
