import random

def dice_game():
    user_score, computer_score = 0, 0

    while True: 
        print("\n---Let's play Dice Roll Game ---")

        user = int(input("Enter your number(1,6):"))
        if 1 <= user <= 6:
            computer = random.randint(1, 6)

            print("You rolled:", user)
            print("Computer rolled:", computer)
            
            if user > computer:
                print("Result: You Win!")
                user_score += 1
            elif user < computer:
                print("Result: Computer Wins!")
                computer_score += 1
            else:
                print("Result: It's a Draw!")
        else:
            print("Invalid input.")
            break
        print(f"\nCurrent Scores - You: {user_score}, Computer: {computer_score}\n")
dice_game()            