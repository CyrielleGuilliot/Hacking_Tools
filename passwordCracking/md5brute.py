#!/usr/bin/python

from termcolor import colored
import hashlib

def tryOpen(wordlist):
    global pass_file
    try:
        pass_file = open(worldlist, 'r')
    except:
        print(colored("[!!] Could not open the wordlist file. Please check the path and try again.", 'red'))
        quit()


pass_hash = input("[*] Enter the MD5 hash value: ")
worldlist = input("[*] Enter the path to the wordlist: ")
tryOpen(worldlist)

for word in pass_file:
    print(colored("[-] Testing: " + word.strip('\n'), 'red'))
    enc_wrd = word.encode('utf-8')
    md5digest = hashlib.md5(enc_wrd.strip()).hexdigest()

    if md5digest == pass_hash:
        print(colored("[+] Password Found: " + word, 'green'))
        exit()
print(colored("[!!] Password Not Found in Wordlist.", 'red'))