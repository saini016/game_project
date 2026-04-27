
import random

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

def start_game():
    print("Welcome to Stone, Paper, Scissors!")
    print("----------------------------------")
    
    while True:
        user_choice = input("Enter stone, paper, or scissors (or 'quit' to exit): ").lower()
        
        if user_choice == "quit":
            print("Thanks for playing!")
            break
            
        # Fixing 1 problem 
        # To check if input is valid or not 
        if user_choice != "stone" and user_choice != "paper" and user_choice != "scissors":
            print("Invalid input! Please check your spelling.")
            print("\n")
            continue
        
        options = ["stone", "paper", "scissors"]
        computer_choice = random.choice(options)
        
        print("You chose:", user_choice)
        print("Computer chose:", computer_choice)
        
        check_winner(user_choice, computer_choice)
        print("\n")

start_game()