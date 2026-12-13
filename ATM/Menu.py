from services import check_balance, deposit, withdraw
from statements import show_statement

def display_menu():
    """Display the ATM menu and handle user choices"""
    while True:
        print("     WELCOME TO ATM MENU     ")
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Transaction Statement")
        print("5. Exit")
        print("="*30)
        
        choice = input("Enter your choice (1-5): ")
        
        if choice == "1":
            check_balance()
        elif choice == "2":
            deposit()
        elif choice == "3":
            withdraw()
        elif choice == "4":
            show_statement()
        elif choice == "5":
            print("\nThank you for using ATM. Goodbye!")
            break
        else:
            print("Invalid choice! Please enter a number between 1 and 5.")

if __name__ == "__main__":
    display_menu()
