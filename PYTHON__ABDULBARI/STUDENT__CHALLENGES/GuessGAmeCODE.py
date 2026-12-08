import random

n = random.randint(1, 10)

while True:
    guess = int(input("Enter a Number: "))

    if guess < n:
        print("Number is lesser")
    elif guess > n:
        print("Number is bigger")
    else:
        print("You got the guessed number")
        break