#!/usr/bin/python

from urllib.request import urlopen
import hashlib
from termcolor import colored

sha1hash = input("[*] Enter the SHA1 hash value: ")
passlist = str(urlopen('https://gist.githubusercontent.com/richardkundl/b68afdcf68240dcff50a/raw/9d3599897308553ba3fcd24baef5a4cb8f6f57b6/10k-common-passwords').read(), 'utf-8')

for password in passlist.split('\n'):
    hashGuess = hashlib.sha1(bytes(password, 'utf-8')).hexdigest()
    if hashGuess == sha1hash:
        print(colored("[+] Password Found: " + str(password), 'green'))
        quit()
    else:
        print(colored("[-] Password Guess: " + str(password) + " does not match , trying next...", 'red'))
print("[-] Password Not Found in List")
