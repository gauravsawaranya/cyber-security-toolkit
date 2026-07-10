from colorama import Fore
import string

def password_strength():

    print(Fore.CYAN + "\n========== PASSWORD STRENGTH CHECKER ==========\n")

    password = input("Enter Password: ")

    score = 0
    suggestions = []

    if len(password) >= 8:
        score += 1
    else:
        suggestions.append("Use at least 8 characters.")

    if any(c.isupper() for c in password):
        score += 1
    else:
        suggestions.append("Add uppercase letters.")

    if any(c.islower() for c in password):
        score += 1
    else:
        suggestions.append("Add lowercase letters.")

    if any(c.isdigit() for c in password):
        score += 1
    else:
        suggestions.append("Add numbers.")

    if any(c in string.punctuation for c in password):
        score += 1
    else:
        suggestions.append("Add special characters.")

    print("\nScore :", score, "/5")

    if score <= 2:
        print(Fore.RED + "\nStrength : WEAK")
    elif score == 3 or score == 4:
        print(Fore.YELLOW + "\nStrength : MEDIUM")
    else:
        print(Fore.GREEN + "\nStrength : STRONG")

    if suggestions:
        print("\nSuggestions:")
        for s in suggestions:
            print(" -", s)

    input("\nPress Enter to continue...")