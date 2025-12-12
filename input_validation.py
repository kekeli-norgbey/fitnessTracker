def get_non_empty_string(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Error: Input cannot be empty. Please enter a valid"
              " response.")



def get_positive_integer(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value > 0:
                return value
            print("Error: Please enter a positive integer.")

        except ValueError:
            print("Error: Invalid input .Please enter a valid integer")


def get_non_negative_integer(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value >=0:
                return  value
            print("Error: Please enter a  non-negative integer.")

        except ValueError:
            print("Error: Invalid input .Please enter a valid integer")

