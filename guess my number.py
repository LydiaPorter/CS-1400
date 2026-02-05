import random 
rng = random.Random()
number = rng.randrange(1, 1000)

guesses = 0
while True:
    guess = int(input(rng + "\nGuess my number between 1 and 1000: "))
    guesses += 1
    if guess > number:
        rng += str(guess) + " is too high.\n"
    elif guess < number:
        rng += str(guess) + " is too low.\n"
    else: break

input("\n\nGreat, you go it in {0} guesses!\n\n."format(guesses))