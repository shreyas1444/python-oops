import random

user = input("Enter stone, paper or scissors: ")

computer = random.choice(["stone", "paper", "scissors"])

print("Computer chose:", computer)

if user == computer:
    print("Match Draw!")

elif user == "stone" and computer == "scissors":
    print("You Win!")

elif user == "paper" and computer == "stone":
    print("You Win!")

elif user == "scissors" and computer == "paper":
    print("You Win!")

elif user == "stone" and computer == "paper":
    print("Computer Wins!")

elif user == "paper" and computer == "scissors":
    print("Computer Wins!")

elif user == "scissors" and computer == "stone":
    print("Computer Wins!")

else:
    print("Invalid Input!")
