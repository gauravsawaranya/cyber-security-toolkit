import hashlib
from colorama import Fore

def file_hash():

    print(Fore.CYAN + "\n========== FILE HASH ==========\n")

    path = input("Enter File Path: ")

    try:

        with open(path, "rb") as f:

            data = f.read()

        print()

        print("MD5    :", hashlib.md5(data).hexdigest())
        print("SHA1   :", hashlib.sha1(data).hexdigest())
        print("SHA256 :", hashlib.sha256(data).hexdigest())
        print("SHA512 :", hashlib.sha512(data).hexdigest())

    except FileNotFoundError:
        print(Fore.RED + "\nFile Not Found")