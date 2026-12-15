import random

MAX_ATTEMPTS = 5


def play_round():
    secret = random.randint(1, 20)
    attempts = 0                     

    while attempts < MAX_ATTEMPTS:
        try:
            guess = int(input(f"Guess the number (1-20) - attempt {attempts + 1}/{MAX_ATTEMPTS}: "))
        except ValueError:
            print("Please enter a whole number.")
            continue    

        if guess < 1 or guess > 20:
            print("Your guess must be between 1 and 20.")
            continue

        attempts += 1

        if guess < secret:
            print("Too low!")
        elif guess > secret:
            print("Too high!")
        else:
            print(f"Correct! You guessed {secret} in {attempts} attempt(s).")
            return

    print(f"Sorry, you have used all {MAX_ATTEMPTS} attempts. The number was {secret}.")


def main():
    print("=== Number Guessing Game ===")
    while True:
        play_round()
        again = input("Play again? (yes/no): ").strip().lower()
        if again != "y":
            print("Thanks for playing see you soon goodbye")
            break


main()
