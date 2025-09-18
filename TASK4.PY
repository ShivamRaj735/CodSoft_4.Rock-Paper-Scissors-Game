import random

print("----- ROCK PAPER SCISSORS GAME -----")

# Scores
user_score = 0
computer_score = 0

# Game loop
while True:
    print("\nChoose: rock, paper, or scissors")
    user_choice = input("Your choice: ").lower()
    choices = ["rock", "paper", "scissors"]
    
    if user_choice not in choices:
        print("Invalid choice! Please choose rock, paper, or scissors.")
        continue

    # Computer choice
    computer_choice = random.choice(choices)
    print("Computer chose:", computer_choice)

    # Game logic
    if user_choice == computer_choice:
        print("It's a tie!")
    elif (user_choice == "rock" and computer_choice == "scissors") or \
         (user_choice == "paper" and computer_choice == "rock") or \
         (user_choice == "scissors" and computer_choice == "paper"):
        print("You win this round!")
        user_score += 1
    else:
        print("Computer wins this round!")
        computer_score += 1

    # Show scores
    print("Score -> You:", user_score, " Computer:", computer_score)

    # Play again?
    play_again = input("Do you want to play again? (yes/no): ").lower()
    if play_again != "yes":
        print("\nFinal Score -> You:", user_score, " Computer:", computer_score)
        print("Thanks for playing! Goodbye ")
        break
