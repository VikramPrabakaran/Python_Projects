
import calc as ca

user_info = {
    "name": "Vikram Prabakaran",
    "account_number": "0987654321",
    "balance": 10000,
    "pin": 1234
}


def user_data():
    if user_info and user_info["name"]:
        return (
            f"Welcome {user_info['name']}! "
            f"Your account number is {user_info['account_number']} "
            f"and your current balance is ${user_info['balance']}."
        )
    else:
        return "User information is not available."


def withdraw(withdraw_amount):
    balance = user_info["balance"]

    if withdraw_amount <= 0:
        return "Please enter a valid amount."

    elif withdraw_amount > balance:
        return "Insufficient balance."

    else:
        balance = ca.withdraw_calc(withdraw_amount, balance)
        user_info["balance"] = balance
        return balance


def deposit(deposit_amount):
    balance = user_info["balance"]

    if deposit_amount <= 0:
        return "Please enter a valid amount."

    else:
        balance = ca.deposit_calc(deposit_amount, balance)
        user_info["balance"] = balance
        return balance


def check_balance():
    return user_info["balance"]


def main():

    pin = int(input("Please enter your PIN: "))

    if pin == user_info["pin"]:

        print("Welcome to the ATM!")
        print("-" * 48)
        print(user_data())
        print("-" * 48)

        while True:

            print("\n1. Withdraw")
            print("2. Deposit")
            print("3. Check Balance")
            print("4. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":

                amount = int(input("Enter withdrawal amount: "))
                result = withdraw(amount)
                print("Result:", result)

            elif choice == "2":

                amount = int(input("Enter deposit amount: "))
                result = deposit(amount)
                print("Result:", result)

            elif choice == "3":

                print("Current Balance:", check_balance())

            elif choice == "4":

                print("Thank you for using the ATM. Goodbye!")
                break

            else:
                print("Invalid option. Please try again.")

    else:
        print("Invalid PIN. Please try again.")


if __name__ == "__main__":
    main()