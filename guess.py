import random

correct_number = random.randint(1, 20)
attempts = 0

while True:
    user_input = int(input("Guess the correct number (1-20): "))
    attempts += 1

    if user_input == correct_number:
        print("Congratulations! You guessed the correct number.")
        print("Attempts:", attempts)
        break
    elif user_input < correct_number:
        print("Too low!")
    else:
        print("Too high!")