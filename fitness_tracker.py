from input_validation import get_positive_integer
from exercise import log_exercise, show_summary

def ask_for_choice():
    print("Welcome to the Fitness Tracker!")
    print("1. Log exercise")
    print("2. Show summary")
    print("3. Exit")

    choice = get_positive_integer("Choose an option(1-3): ")
    return choice

def main():
    while True:
        choice = ask_for_choice()
        if choice == 1:
            log_exercise()

        elif choice == 2:
            show_summary()

        elif choice == 3:
            print("Exiting the Fitness Tracker. Goodbye!")
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()