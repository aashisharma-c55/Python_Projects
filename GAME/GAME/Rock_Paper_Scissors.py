import random


def game():
    user_score, computer_score = 0, 0

    while True:
        print("\n---Let's play Stone Paper Scissors ---")
        choices = ["stone", "paper", "scissors"]
        
        user = input("Enter stone / paper / scissors: ").lower()

        computer = random.choice(choices)
        print("Computer chose:", computer)
        
        if user == computer:
            print("Result: It's a Draw!")
        elif (user == "stone" and computer == "scissors") or \
            (user == "paper" and computer == "stone") or \
            (user == "scissors" and computer == "paper"):
            print("You Win!")
            user_score += 1
        else:
            print("Computer Wins!")
            computer_score += 1

        print(f"\nCurrent Scores - You: {user_score}, Computer: {computer_score}\n")
game()