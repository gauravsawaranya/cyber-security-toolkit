import base64
from colorama import Fore

def base64_tool():

    while True:

        print(Fore.CYAN + "\n========== BASE64 TOOL ==========\n")

        print("1. Encode Text")
        print("2. Decode Text")
        print("0. Back")

        choice = input("\nSelect Option : ")

        if choice == "1":

            text = input("\nEnter Text : ")

            encoded = base64.b64encode(text.encode()).decode()

            print(Fore.GREEN + "\nEncoded Text:\n")
            print(encoded)

            input("\nPress Enter...")

        elif choice == "2":

            text = input("\nEnter Base64 : ")

            try:

                decoded = base64.b64decode(text).decode()

                print(Fore.GREEN + "\nDecoded Text:\n")
                print(decoded)

            except:

                print(Fore.RED + "\nInvalid Base64 Input")

            input("\nPress Enter...")

        elif choice == "0":

            break

        else:

            print(Fore.RED + "\nInvalid Choice")