import numpy as np
import random

ascii_choice = {
    "rock" : """
    _
---'   ____)
        (____)
        (____)
        (____)
---.__  (___)
""",

"paper" : """
    ____
---'   __)______
           ______)
          ________)
         ________)
---.___________)
""",

"scissors" : """
    ___
---'  __)____
          _____)
       _________)
      (___)
---.__(__)
"""}





choices = ["rock", "paper", "scissors"]
choice_num = {"rock": 0, "paper": 1, "scissors": 2}

results = np.array([
    [0, 2, 1],
    [1, 0, 2],
    [2, 1, 0]
])

print("Welcome to the Rock, Paper, Scissors game:")
user_input= input("Press Enter to continue or type (Help) for the rules help:\n").lower()
if user_input == "help":
    print("""             
               *********** RULES **********
               1) You choose and the computer chooses
               2)Rock smashes Scissors -> Rock wins
               3)Scissors cut paper -> Scissors win
               4) Paper covers Rock -> Paper wins
               """)
user_choice = input("Enter your choice (rock, paper, scissors):").lower()
if user_choice not in choices:
  print("Invalid input.")
else:
  print(f"You choose: \n{ascii_choice[user_choice]}")
  user_num = choice_num[user_choice]
  computer_num = random.randint(0,2)
  computer_choice = choices[computer_num]
  print(f"\nComputer choose: \n{ascii_choice[computer_choice]}")


  result = results[user_num, computer_num]

  if result == 0:
      print("It's a tie!")
  elif result == 1:
      print("You win!")

  else:
      print("You lose!")

