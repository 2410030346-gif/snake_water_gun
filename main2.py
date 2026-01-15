import random
n=random.randint(1,100)
a=-1
guesses=0
while(a!=n):
    a=int(input("enter your guess between 1 to 100: "))
    guesses+=1
    if(a<n):
        print("too low")
    elif(a>n):
        print("too high")
    else:
        print(f"you guessed it right in {guesses} attempts")