users = {}

while True:
    print("\n1. Register  2. Login")
    choice = input("Select: ")

    if choice == "1":
        name = input("Name: ")
        phone = input("Phone: ")
        email = input("Email: ")
        password = input("Password: ")
        users[name] = {"phone": phone, "email": email, "password": password}
        print("Registration successful!")

    elif choice == "2":
        name = input("Name: ")
        password = input("Password: ")

        if name in users and users[name]["password"] == password:
            print("Welcome to Dashboard,")
        else:
            print("Invalid password")
            if input("Forgot password? (yes/no): ") == "yes":
                email = input("Email: ")
                phone = input("Phone: ")
                if name in users and users[name]["email"] == email and users[name]["phone"] == phone:
                    users[name]["password"] = input("New password: ")
                    print("Password reset successful!")
                else:
                    print("Invalid Information")f