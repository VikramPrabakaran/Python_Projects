def withdraw_calc(balance, amount):

    if amount > balance:
        return "Insufficient funds"
    else:
        return balance - amount

def deposit_calc(balance, amount):
    return balance + amount