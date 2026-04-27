import random

def check_winner(user, computer):
    if user == computer:
        print("Result: It's a tie!")
    elif (user == "r" and computer == "s") or \
         (user == "p" and computer == "r") or \
         (user == "s" and computer == "p"):
        print("Result: You win!")
    else:
        print("Result: Computer wins!")

def start_game():
    while True:
        user_choice = input("Enter r, p, s or q: ")

        if user_choice == "q":
            print("Thanks for playing!")
            break

        if user_choice not in ["r", "p", "s"]:
            print("Invalid input! Please check your spelling.\n")
            continue

        computer_choice = random.choice(["r", "p", "s"])

        print("You chose:", user_choice)
        print("Computer chose:", computer_choice)

        check_winner(user_choice, computer_choice)  # ✅ NOW IT WORKS

        print("\n")

start_game()