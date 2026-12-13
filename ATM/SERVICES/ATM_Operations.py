# services.py - Banking Operations Module

# Shared state
balance = 1000
history = []

def check_balance():
    """Display current account balance"""
    print("Your balance is:", balance)

def deposit():
    """Handle deposit transactions"""
    global balance
    try:
        amt = int(input("Enter amount to deposit: "))
        if amt <= 0:
            print("Amount must be positive!")
            return
        balance += amt
        history.append(f"Deposited {amt}")
        print("Money deposited successfully")
    except ValueError:
        print("Invalid amount! Please enter a valid number.")

def withdraw():
    """Handle withdrawal transactions"""
    global balance
    try:
        amt = int(input("Enter amount to withdraw: "))
        if amt <= 0:
            print("Amount must be positive!")
            return
        if amt > balance:
            print("Insufficient balance")
        else:
            balance -= amt
            history.append(f"Withdrawn {amt}")
            print("Please collect your cash")
    except ValueError:
        print("Invalid amount! Please enter a valid number.")
