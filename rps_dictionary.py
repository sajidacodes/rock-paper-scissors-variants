
import random

choice ={
    "rock":"""
    _
---'   ____)
        (____)
        (____)
        (____)
---.__  (___)
""",
"paper":"""
    ____
---'   __)______
           ______)
          ________)
         ________)
---.___________)
""",
"scissors": """
    ___
---'  __)____
          _____)
       _________)
      (___)
---.__(__)
"""}

rules = {"rock": "scissors",
         "scissors": "paper",
         "paper": "rock"}


print("Welcome to the Rock, Paper, Scissors game:")
user_input = input("Press Enter to continue or type (Help) for the rules:\n").lower()
if user_input == "help":
    print("""             
               *********** RULES **********
               1) You choose and the computer chooses
               2)Rock smashes Scissors -> Rock wins
               3)Scissors cut paper -> Scissors win
               4) Paper covers Rock -> Paper wins
               """)
user_choice = input("Enter your choice (rock, paper, scissors):\n ").lower()
if user_choice not in choice:
  print("Invalid input. Please enter rock, paper, or scissors.")
  


else:
    print(f"You chose:\n{choice[user_choice]}")
    computer_choice = random.choice(list(choice.keys()))
    print(f"\nComputer chose: \n{choice[computer_choice]}")

    if user_choice == computer_choice:
        print("It's a draw")

    elif rules[user_choice] == computer_choice:
        print("You win!")
    else:
        print("You lose!")




