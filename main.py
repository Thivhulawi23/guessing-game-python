import random
print("Welcome to the Number Guessing Game!")
print()

secret_number = random.randint(1, 100)

# print(secret_number)

guess = int(input("Guess the number between 1 and 100: "))
"""
if guess < secret_number:
    print("Too low! Try again.")
elif guess > secret_number:
    print("Too high! Try again.")
else:
    print("Congratulations! You guessed the number.")
"""

while guess != secret_number:
    guess = int(input("Guess the number between 1 and 100: "))

    if guess < secret_number:
        print("Too low! Try again.")
    elif guess > secret_number:
        print("Too high! Try again.")
    else:
        print("Congratulations! You guessed the number.")
