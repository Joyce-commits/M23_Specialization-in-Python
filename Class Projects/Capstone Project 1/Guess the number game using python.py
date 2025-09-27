import random

def guess_the_number():
  
    # Plays a guess the number game.
    # The computer generates a random number, and the user tries to guess it.
   
    print("Welcome to the Guess the Number game!")
    print("I'm thinking of a number between 1 and 100.")

    # Generate a random number between 1 and 100 (inclusive)
    secret_number = random.randint(1, 100)
    attempts = 0

    while True:
        try:
            user_guess = int(input("Enter your guess: "))
            attempts += 1

            if user_guess < 1 or user_guess > 100:
                print("Please guess a number within the range of 1 to 100.")
            elif user_guess < secret_number:
                print("Too low! Try again.")
            elif user_guess > secret_number:
                print("Too high! Try again.")
            else:
                print(
                    f"Congratulations! You guessed the number {secret_number} in {attempts} attempts."
                )
                break  # Exit the loop when the guess is correct

        except ValueError:
            print("Invalid input. Please enter a whole number.")


if __name__ == "__main__":
    guess_the_number()
