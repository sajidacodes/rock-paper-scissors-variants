import random

rock ="""
    _
---'   ____)
        (____)
        (____)
        (____)
---.__  (___)
"""
paper="""
    ____
---'   __)______
           ______)
          ________)
         ________)
---.___________)
"""
scissors= """
    ___
---'  __)____
          _____)
       _________)
      (___)
---.__(__)
"""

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

user_choice = input("Enter your choice (rock, paper, scissors):\n").lower()
if user_choice not in ["rock", "paper", "scissors"]:
  print("Invalid input. Please try again.")
else:
  if user_choice == "rock":
    print(f"You chose: \n{rock}")
  elif user_choice == "paper":
    print(f"You chose: \n{paper}")
  else:
    print(f"You chose: \n{scissors}")
  computer_choice = random.choice(["rock", "paper", "scissors"])
  if computer_choice == "rock":
    print(f"Computer chose: \n{rock}")
  elif computer_choice == "paper":
    print(f"Computer chose: \n{paper}")
  else:
    print(f"Computer chose: \n{scissors}")

  if user_choice == computer_choice:
    print("It's a draw!")
  elif(
      user_choice == "rock" and computer_choice == "scissors"
      or
      user_choice == "paper" and computer_choice == "rock"
      or
      user_choice == "scissors" and computer_choice == "paper"
      ):
   print("You win!")
  else:
    print("You lose!")


