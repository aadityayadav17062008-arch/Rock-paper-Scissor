import random
a =["Rock","paper","Scissor"]

while True:
    x = input(("(Rock/Paper/Scissor)? : "))
    b = random.choice(a)
    print("Computer choosed :",b)

    if b == "Rock" and x== "Scissor":
        print("computer Wins")
    elif b == "Paper" and x == "Rock":
        print("computer Wins")
    elif b == "Scissor" and x == "Paper":
        print("computer Wins")
    elif b == "Rock" and x == "Rock":
        print("It was an Draw !")
    elif b == "Paper" and x == "Paper":
        print("It was an Draw !")
    elif b == "Scissor" and x == "Scissor":
        print("It was an Draw !")
    elif b == "Rock" and x == "Paper":
        print("Congrats you won 🎉")
    elif b == "Paper" and x == "Scissor":
        print("Congrats you won 🎉")
    elif b == "Scissor" and x == "Rock":
        print("Congrats You Won 🎉")

   
   