def atm():
    balance = 10000
    print("Welcome to ATM")
    print("Insert ATM Card")
    pin = int(input("Enter PIN: "))
    if pin == 1234:
        print("Name: Vikram")
        print("Account Number: 0987654321")
        a = input("Do you want to proceed? (Y/N): ")
        if a.lower() == "y" or a.lower() == "yes":
            print("\n1. Check Balance")
            print("2. Withdraw Cash")
            print("3. Deposit Cash")
            b = int(input("Enter your choice: "))
            if b == 1:
                print("Available Balance:", balance)
            elif b == 2:
                c = int(input("Enter withdrawal amount: "))
                if c > 0 and c <= balance:
                    balance = balance - c
                    print("Please collect your cash")
                    print("Remaining Balance:", balance)
                elif c > balance:
                    print("Insufficient Balance")
                else:
                    print("Enter a valid amount")
            elif b == 3:
                c = int(input("Enter deposit amount: "))
                if c > 0:
                    balance = balance + c
                    print("Updated Balance:", balance)
                else:
                    print("Enter a valid amount")
            else:
                print("Invalid Option")
        else:
            print("Thank you! Visit Again.")
    else:
        print("Incorrect PIN")
atm()
