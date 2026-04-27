import random

# Function to figure out who won
def check_winner(user, computer):
    if user == computer:
        print("Result: It is a tie!")
    elif user == "stone" and computer == "scissors":
        print("Result: You win!")
    elif user == "paper" and computer == "stone":
        print("Result: You win!")
    elif user == "scissors" and computer == "paper":
        print("Result: You win!")
    else:
        print("Result: Computer wins!")

# Function to run the main game
def start_game():
    print("Welcome to Stone, Paper, Scissors!")
    print("-----------------------------------")

    while True:
        # Get input
        user_choice = input("Enter stone, paper, or scissors (or 'quit' to exit): ")

        # Check if they want to quit
        if user_choice == "quit":
            print("Thanks for playing!")
            break

        # Check whether the input is valid or not
        if user_choice != "stone" and user_choice != "paper" and user_choice != "scissors":
            print("Input not valid")
            print("\n")
            continue

        # Computer makes a choice
        options = ["stone", "paper", "scissors"]
        computer_choice = random.choice(options)

        print("You chose:", user_choice)
        print("Computer chose:", computer_choice)

        # Call the other function to print the winner
        check_winner(user_choice, computer_choice)

        print("\n")  # Blank line for the next round

# Call the function to start the game
start_game()