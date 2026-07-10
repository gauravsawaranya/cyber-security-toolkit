import hashlib
from colorama import Fore

def hash_generator():
    print(Fore.CYAN + "\n========== HASH GENERATOR ==========\n")

    text = input("Enter text: ")

    print("\nSelect Algorithm")
    print("1. MD5")
    print("2. SHA1")
    print("3. SHA224")
    print("4. SHA256")
    print("5. SHA384")
    print("6. SHA512")

    choice = input("\nChoice: ")

    algorithms = {
        "1": hashlib.md5,
        "2": hashlib.sha1,
        "3": hashlib.sha224,
        "4": hashlib.sha256,
        "5": hashlib.sha384,
        "6": hashlib.sha512
    }

    if choice not in algorithms:
        print(Fore.RED + "\nInvalid Choice")
        return

    result = algorithms[choice](text.encode()).hexdigest()

    print(Fore.GREEN + "\nGenerated Hash:\n")
    print(result)