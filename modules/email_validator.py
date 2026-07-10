import validators
from colorama import Fore

def email_validator():

    print(Fore.CYAN + "\n========== EMAIL VALIDATOR ==========\n")

    email = input("Enter Email : ")

    if validators.email(email):

        print(Fore.GREEN + "\nValid Email Address")

    else:

        print(Fore.RED + "\nInvalid Email Address")

    input("\nPress Enter...")