import random
secret = random.randint(1, 100)

count = 0
while True:
    guess = int(input("Guess a number between 1 and 100 : "))
    count += 1
    if guess > secret:
        print("Too high")
    elif guess < secret:
        print("Too low")
    else:
        if count == 1:
             print(f"Correct! You took {count} guess.")
        else:
            print(f"Correct! You took {count} guesses.")
        break    
