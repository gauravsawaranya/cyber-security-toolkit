import random
import string


def generate_password():

    print("\n========== PASSWORD GENERATOR ==========\n")

    while True:

        try:
            length = int(input("Enter Password Length : "))

            if length < 4:
                print("\nPassword length must be at least 4.\n")
                continue

            break

        except ValueError:
            print("\nPlease enter a valid number.\n")

    uppercase = input("Include Uppercase (Y/N): ").strip().lower() == "y"
    lowercase = input("Include Lowercase (Y/N): ").strip().lower() == "y"
    numbers = input("Include Numbers (Y/N): ").strip().lower() == "y"
    symbols = input("Include Symbols (Y/N): ").strip().lower() == "y"

    characters = ""

    if uppercase:
        characters += string.ascii_uppercase

    if lowercase:
        characters += string.ascii_lowercase

    if numbers:
        characters += string.digits

    if symbols:
        characters += string.punctuation

    if characters == "":
        print("\nERROR : Select at least one character type.")
        input("\nPress Enter to continue...")
        return

    password = "".join(random.choice(characters) for _ in range(length))

    print("\n" + "=" * 50)
    print("Generated Password")
    print("=" * 50)
    print(password)
    print("=" * 50)

    input("\nPress Enter to continue...")