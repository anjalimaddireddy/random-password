import random
import string

def generate_password(length, char_types):
    """
    Generates a random password based on specified length and character types.

    Args:
        length (int): The desired length of the password.
        char_types (list): A list of character types to include
                           ('letters', 'numbers', 'symbols').

    Returns:
        str: The generated password, or an error message if inputs are invalid.
    """
    characters = ""
    if 'letters' in char_types:
        characters += string.ascii_letters
    if 'numbers' in char_types:
        characters += string.digits
    if 'symbols' in char_types:
        characters += string.punctuation

    if not characters:
        return "Error: No character types selected. Please choose at least one."

    if length <= 0:
        return "Error: Password length must be a positive number."

    password = ''.join(random.choice(characters) for _ in range(length))
    return password

def main():
    print("--- Random Password Generator (Command-Line) ---")

    while True:
        try:
            length = int(input("Enter desired password length: "))
            if length <= 0:
                print("Invalid length. Please enter a positive integer.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter a number for length.")

    print("Choose character types to include (type 'yes' or 'no'):")
    include_letters = input("Include letters (a-z, A-Z)? (yes/no): ").lower() == 'yes'
    include_numbers = input("Include numbers (0-9)? (yes/no): ").lower() == 'yes'
    include_symbols = input("Include symbols (!@#$%, etc.)? (yes/no): ").lower() == 'yes'

    selected_types = []
    if include_letters:
        selected_types.append('letters')
    if include_numbers:
        selected_types.append('numbers')
    if include_symbols:
        selected_types.append('symbols')

    if not selected_types:
        print("You must select at least one character type. Please try again.")
        return # Exit if no types are selected

    password = generate_password(length, selected_types)

    print("\nGenerated Password: ", password)

if __name__ == "__main__":
    main()