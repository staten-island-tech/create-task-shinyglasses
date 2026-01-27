import random
#
userGuesses = []

numberToGuess = random.randint(1, 10)
while True:
    userInput = input('Guess a random number between 1 and 10: ')
    
    if not userInput.isdigit():
        print("Invalid input. Please enter a number.")
        continue
    guess = int(userInput)
    userGuesses.append(guess)

    if guess == numberToGuess:
        print("Yay! You're right.")
        print(f"You took {len(userGuesses)} guesses.")
        break
    elif guess < numberToGuess:
        print("Too low! Try again.")
    else:
        print("Too high! Try again.")
