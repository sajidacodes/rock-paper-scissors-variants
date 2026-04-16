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
choic = random.choice(["rock", "paper", "scissors"])
print("Welcome to the Rock, Paper, Scissors game:")
user_input = input("Press Enter to continue or type (Help) for the rules:\n").lower()
if user_input =="help":
  print("""             
               *********** RULES **********
               1) You choose and the computer chooses
               2)Rock smashes Scissors -> Rock wins
               3)Scissors cut paper -> Scissors win
               4) Paper covers Rock -> Paper wins
               """)
user_choice = input("Enter your choice (rock, paper, scissors):\n ").lower()
if user_choice in ["rock", "paper", "scissors"]:
  if user_choice == "rock" and choic == "rock":
    print("*** It's a draw ***")
    print("You chose:")
    print(rock)
    print("\nComputer chose:")
    print(rock)
  elif user_choice == "paper" and choic == "paper":
    print("*** It's a draw ***")
    print("You chose:")
    print(paper)
    print("\nComputer chose:")
    print(paper)
  elif user_choice == "scissors" and choic == "scissors":
    print("*** It's a draw ***")
    print("You chose:")
    print(scissors)
    print("\nComputer chose:")
    print(scissors)
  elif user_choice == "rock" and choic == "scissors":
   print("*** You win ***")
   print("You chose:")
   print(rock)
   print("\nComputer chose:")
   print(scissors)
  elif  user_choice == "rock" and choic == "paper":
   print("*** You lose ***")
   print("You chose:")
   print(rock)
   print("\nComputer chose:")
   print(paper)
  elif user_choice == "scissors" and choic == "paper":
   print("*** You win ***")
   print("You chose:")
   print(scissors)
   print("\nComputer chose:")
   print(paper)
  elif user_choice == "scissors" and choic == "rock":
   print("*** You lose ***")
   print("You chose:")
   print(scissors)
   print("\nComputer chose:")
   print(rock)
  elif user_choice == "paper" and choic == "rock":
   print("*** You win ***")
   print("You chose:")
   print(paper)
   print("\nComputer chose:")
   print(rock)
  elif user_choice == "paper" and choic == "scissors":
   print("*** You lose ***")
   print("You chose:")
   print(paper)
   print("\nComputer chose:")
   print(scissors)
  else:
   print("Invalid input. Please try again.")
else:
  print("Invalid input. Please try again.")



  

