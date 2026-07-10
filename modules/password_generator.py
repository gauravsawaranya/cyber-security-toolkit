import random
import string

def generate_password():

    print("\n========== PASSWORD GENERATOR ==========\n")

    try:
        length = int(input("Enter password length: "))

        if length < 4:
            print("\nPassword length should be at least 4.")
            return

        uppercase = input("Include Uppercase? (y/n): ").lower() == "y"
        lowercase = input("Include Lowercase? (y/n): ").lower() == "y"
        numbers = input("Include Numbers? (y/n): ").lower() == "y"
        symbols = input("Include Symbols? (y/n): ").lower() == "y"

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
            print("\nSelect at least one option.")
            return

        password = "".join(random.choice(characters) for _ in range(length))

        print("\nGenerated Password\n")
        print(password)

    except ValueError:
        print("\nPlease enter a valid number.")