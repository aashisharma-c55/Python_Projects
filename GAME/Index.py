from GAME.Rock_Paper_Scissors  import main as game
from GAME.Dice_Roll import main as dice_game
def main():
    while True:
        print("\n--- Game Menu ---")
        print("1. Stone Paper Scissors")
        print("2. Dice Roll Game")
        print("3. Exit")
        
        choice = input("Enter your choice: ")
        
        if choice == "1":
            game()
        elif choice == "2":
            dice_game()
        elif choice == "3":
            print("Thank you for playing!")
            break
main()