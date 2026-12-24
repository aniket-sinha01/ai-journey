import random

from pluralize import pluralize
from input_helpers import get_int
#random.seed(42)
secret = random.randint(1, 100)

guesses = []
while True:
    guess = get_int("Guess a number between 1 and 100 : ")
    
    if guess in guesses:
        print("You already guessed that!")
    else:
        guesses.append(guess) 
        if guess > secret:
            print("Too high")
        elif guess < secret:
            print("Too low")
        else:
            guess_text = pluralize(len(guesses), "guess", "guesses")
            print(f"Correct! You took {guess_text}: {guesses}")
            break    
