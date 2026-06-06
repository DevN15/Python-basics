import random
def primecheck(x):
    IsPrime = True
    if x > 2:
        for i in range(2, x):
            if x % i == 0:
                IsPrime = False
        if IsPrime:
            print(x)



def primeprint(y ):
    for x in range(2,y+1):
        if primecheck(x):
            print(x)

#primeprint(200)

def listcheck(a,b,c,d,e):
     mylist = [a,b,c,d,e]
     listconfirm=False
     check=int(input("Check a number: "))
     for x in mylist:
         if x == check:
             listconfirm=True
     if listconfirm:
         print(f"{check} is in the list")
     else:
         print(f"{check} is not in the list")

#listcheck(1,2,3,4,5)

def minimumlist(mylist):
     smallest=mylist[0]
     for x in mylist:
         if x < smallest:
             smallest = x
     print(f"{smallest} is the smallest number")
#minimumlist([5,3,4,2,6])

def listsum(mylist):
    total=0
    for x in mylist:
        total+=x
    print(f"The sum is {total}")

#listsum([1,2,3,4,5])

def reverselist(mylist):
    reverselist=[]
    for i in range(len(mylist)):
        reverselist.append(mylist[len(mylist)-i-1])
    print(reverselist)

#reverselist([1,2,3,4,5])

def negativedetect(mylist):
    pos=0
    neg=0
    for x in mylist:
        if x<0:
            neg+=1
    pos=len(mylist)-neg
    print(f"There are {pos} positive and {neg} negative numbers")
#negativedetect([1,-2,3,-4,5])

def listsort(mylist):
    for y in range(len(mylist)):
        for x in range(len(mylist)-1):
            if mylist[x]>mylist[x+1]:
                mylist[x],mylist[x+1]=mylist[x+1],mylist[x]


    print(mylist)

#listsort([5,2,3,1,4])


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