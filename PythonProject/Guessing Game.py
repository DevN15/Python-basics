import random

def randomnumber():
    level=int(input("Pick a difficulty level 1=easy 2=medium 3=hard: "))
    if level==1:
        x=100
        attemptcheck=10
    elif level==2:
        x=500
        attemptcheck=7
    elif level==3:
        x=1000
        attemptcheck=3
    secret=random.randint(1,x)
    attempts=1
    userguess=int(input(f"Guess a number from 1-{x}: "))
    while attempts!=attemptcheck and userguess!=secret:
        if userguess<secret:
            print(f"You are lower than the number")
        elif userguess>secret:
            print(f"You are higher than the number")
        userguess = int(input(f"Guess a number from 1-{x}: "))
        attempts+=1

    if userguess==secret:
        print("You guessed the number!")
        print(f"You took {attempts} attempts")
    if attempts==attemptcheck:
        print("No more attempts")
        print(f"The number was {secret}")

randomnumber()