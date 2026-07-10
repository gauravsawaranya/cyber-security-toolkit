import hashlib
from colorama import Fore

def hash_verifier():

    print(Fore.CYAN + "\n========== HASH VERIFIER ==========\n")

    text = input("Enter Original Text: ")
    given_hash = input("Enter Hash: ")

    algorithms = {
        "MD5": hashlib.md5,
        "SHA1": hashlib.sha1,
        "SHA224": hashlib.sha224,
        "SHA256": hashlib.sha256,
        "SHA384": hashlib.sha384,
        "SHA512": hashlib.sha512
    }

    for name, algo in algorithms.items():

        generated = algo(text.encode()).hexdigest()

        if generated == given_hash:
            print(Fore.GREEN + f"\nHash Matched ({name})")
            return

    print(Fore.RED + "\nHash Not Matched")