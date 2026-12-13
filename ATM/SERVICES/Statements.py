# statements.py - Transaction History Module

from services import history

def show_statement():
    """Display transaction history"""
    print("\nTransaction History:")
    if len(history) == 0:
        print("No transactions yet")
    else:
        print("-" * 40)
        for i, item in enumerate(history, 1):
            print(f"{i}. {item}")
        print("-" * 40)
