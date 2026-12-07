users = {}


def register():
    name = input("Name: ")
    phone = input("Phone: ")
    email = input("Email: ")
    password = input("Password: ")
    users[name] = {"phone": phone, "email": email, "password": password}
    print("Registration successful!")


def login():
    name = input("Name: ")
    password = input("Password: ")

    if name in users and users[name]["password"] == password:
        print("Welcome to Dashboard,", name)
    else:
        print("Invalid password")
        if input("Forgot password? (yes/no): ") == "yes":
            reset_password(name)


def reset_password(name):
    email = input("Email: ")
    phone = input("Phone: ")

    if name in users and users[name]["email"] == email and users[name]["phone"] == phone:
        users[name]["password"] = input("New password: ")
        print("Password reset successful!")
    else:
        print("Invalid Information")


while True:
    print("\n1. Register  2. Login")
    choice = input("Select: ")

    if choice == "1":
        register()
    elif choice == "2":
        login()