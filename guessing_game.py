import random

print("==============================")
print("     NUMBER GUESSING GAME")
print("==============================")

number = random.randint(1, 100)
attempts = 0

print("I have selected a number between 1 and 100.")
print("Try to guess it!")

while True:
    try:
        guess = int(input("\nEnter your guess: "))
        attempts += 1

        if guess < 1 or guess > 100:
            print("Enter a number between 1 and 100.")

        elif guess < number:
            print("Too low! Try a higher number.")

        elif guess > number:
            print("Too high! Try a lower number.")

        else:
            print("Congratulations! You guessed correctly!")
            print("Number of attempts:", attempts)
            break

    except ValueError:
        print("Please enter a valid number.")


