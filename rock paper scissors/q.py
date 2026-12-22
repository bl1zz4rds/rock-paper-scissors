improt random

hamleler = ["rock", "paper", "scissors"]

defeat = {
    "rock": "scissors",
    "paper": "rock",
    "scissors": "paper"
}
while True:
    user_choice = input("Enter rock, paper, or scissors (or 'quit' to exit): ").lower()
    if user_choice == "quit":
        print("Thanks for playing!")
        break
    if user_choice not in hamleler:
        print("Invalid choice. Please try again.")
        continue

    computer_choice = random.choice(hamleler)
    print(f"Computer chose: {computer_choice}")

    if user_choice == computer_choice:
        print("It's a tie!")
    elif defeat[user_choice] == computer_choice:
        print("You win!")
    else:
        print("Computer wins!")