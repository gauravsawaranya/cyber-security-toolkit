from urllib.parse import urlparse
from colorama import Fore

def url_parser():

    print(Fore.CYAN + "\n========== URL PARSER ==========\n")

    url = input("Enter URL : ")

    parsed = urlparse(url)

    print(Fore.GREEN + "\nParsed URL\n")

    print("Scheme :", parsed.scheme)
    print("Domain :", parsed.netloc)
    print("Path   :", parsed.path)
    print("Query  :", parsed.query)
    print("Fragment :", parsed.fragment)

    input("\nPress Enter...")