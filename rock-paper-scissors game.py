# Codmetric Internship – Task 5: Rock-Paper-Scissors Game
# Submitted by: Pranesh

import random

choices = ["rock", "paper", "scissors"]

def determine_winner(user, computer):
    if user == computer:
        return "It's a tie!"
    elif (user == "rock" and computer == "scissors") or \
         (user == "paper" and computer == "rock") or \
         (user == "scissors" and computer == "paper"):
        return "You win!"
    else:
        return "Computer wins!"

while True:
    print("\n🎮 Rock-Paper-Scissors Game")
    user_choice = input("Enter your move (rock, paper, scissors) or 'exit' to quit: ").lower()

    if user_choice == "exit":
        print("Thanks for playing! 👋")
        break

    if user_choice not in choices:
        print("❌ Invalid move. Please choose rock, paper, or scissors.")
        continue

    computer_choice = random.choice(choices)
    print(f"🧠 Computer chose: {computer_choice}")
    result = determine_winner(user_choice, computer_choice)
    print(f"✅ Result: {result}")
