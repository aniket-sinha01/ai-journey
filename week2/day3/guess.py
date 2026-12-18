from pluralize import pluralize
import random
secret = random.randint(1, 100)

guesses = []
while True:
    guess = int(input("Guess a number between 1 and 100 : "))
    
    if guess in guesses:
        print("You already guessed that!")
    else:
        guesses.append(guess) 
        if guess > secret:
            print("Too high")
        elif guess < secret:
            print("Too low")
        else:
            word = pluralize(len(guesses), "guess", "guesses")
            print(f"Correct! You took {word}: {guesses}")
            break    
