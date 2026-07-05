import random


choices=["rock","paper","scissors"]
def main():
    comp_guess=random.choice(choices)

    print("Welcome to the game..!")
    print("Enter your guess (between 'rock' 'paper' 'scissors')")

   
    player_guess = input("your choice: ")
    print("computer choice:",comp_guess)
    if player_guess == comp_guess:
         print("Its a tie!")      
    elif (player_guess == "rock" and comp_guess == "scissors") or \
         (player_guess == "paper" and comp_guess == "rock") or \
         (player_guess == "scissors" and comp_guess == "paper"):
        print("You win!!") 
    elif player_guess in choices:
        print("computer win!!")
    else:
        print("enter valid input")
        
main()