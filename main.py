from colorama import Fore, init
import os

from modules.password_generator import generate_password
from modules.password_strength import password_strength
from modules.hash_generator import hash_generator
from modules.hash_verifier import hash_verifier
from modules.file_hash import file_hash
from modules.base64_tool import base64_tool
from modules.url_parser import url_parser
from modules.email_validator import email_validator

init(autoreset=True)


def clear():
    os.system("cls" if os.name == "nt" else "clear")


while True:

    clear()

    print(Fore.CYAN + "=" * 60)
    print(Fore.GREEN + "        CYBER SECURITY TOOLKIT v1.0")
    print(Fore.CYAN + "=" * 60)

    print("""
1. Password Generator
2. Password Strength Checker
3. Hash Generator
4. Hash Verifier
5. File Hash Calculator
6. Base64 Tool
7. URL Parser
8. Email Validator
9. About
0. Exit
""")

    choice = input("Select Option: ")

    if choice == "1":
        clear()
        generate_password()

    elif choice == "2":
        clear()
        password_strength()

    elif choice == "3":
        clear()
        hash_generator()

    elif choice == "4":
        clear()
        hash_verifier()

    elif choice == "5":
        clear()
        file_hash()

    elif choice == "6":
        clear()
        base64_tool()

    elif choice == "7":
        clear()
        url_parser()

    elif choice == "8":
        clear()
        email_validator()

    elif choice == "9":
        clear()
        print(Fore.GREEN + """
============================================================

            CYBER SECURITY TOOLKIT

Developer:
Gaurav Kumar Pandey

Independent Cybersecurity Researcher

CERT-In Hall of Fame Awardee

GitHub:
https://github.com/gauravsawaranya

LinkedIn:
https://linkedin.com/in/gauravsawaranya

============================================================
""")
        input("\nPress Enter to continue...")

    elif choice == "0":
        print(Fore.GREEN + "\nGoodbye!\n")
        break

    else:
        print(Fore.RED + "\nInvalid Choice!")
        input("\nPress Enter to continue...")