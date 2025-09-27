import random

def roll_dice(num_dice, num_sides):
    """Simulates rolling a specified number of dice with a given number of sides."""
    if num_dice <= 0 or num_sides <= 0:
        print("Number of dice and sides must be greater than zero.")
        return []

    rolls = []
    for _ in range(num_dice):
        roll_result = random.randint(1, num_sides)
        rolls.append(roll_result)
    return rolls

def main():
    """Main function to run the dice rolling simulator."""
    while True:
        try:
            num_dice = int(input("Enter the number of dice to roll (e.g., 1, 2): "))
            num_sides = int(input("Enter the number of sides per die (e.g., 6, 20): "))
        except ValueError:
            print("Invalid input. Please enter an integer.")
            continue

        results = roll_dice(num_dice, num_sides)
        if results:
            print(f"Rolling {num_dice} dice with {num_sides} sides each...")
            for i, roll in enumerate(results):
                print(f"Die {i+1}: {roll}")
            print(f"Total sum: {sum(results)}")

        play_again = input("Roll again? (yes/no): ").lower()
        if play_again != 'yes':
            break

    print("Thanks for rolling!")

if __name__ == "__main__":
    main()