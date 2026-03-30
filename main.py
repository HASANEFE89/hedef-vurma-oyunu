from game import generate_target, check_shot, is_valid_input



def main():
    print("=== Target Shooting Game ===")
    print("Grid: 5x5 | You have 5 attempts")
    print()

    target = generate_target()
    attempts = 5




    for attempt in range(1, attempts + 1):
        print(f"Attempt {attempt}/{attempts}")
        user_input = input("Enter coordinates (x y): ").strip()

        if not user_input:
            print("Invalid input. Please enter two numbers between 1 and 5.")
            continue

        if not is_valid_input(user_input):
            print("Invalid input. Please enter two numbers between 1 and 5.")
            continue




        parts = user_input.split()

        guess_x = int(parts[0])

        guess_y = int(parts[1])

        result = check_shot(target, guess_x, guess_y)

        if result == "hit":
            print("Hit! You win!")
            return

        print("Miss!")
        print()



    print(f"Out of attempts! The target was at {target[0]} {target[1]}.")




if __name__ == "__main__":
    main()