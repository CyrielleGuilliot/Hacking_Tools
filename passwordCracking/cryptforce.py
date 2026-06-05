#!/usr/bin/python

from crypt import crypt

def crackPassword(encPass):
    salt = encPass[0:2]
    dictionnary = open('dictionnary.txt', 'r')
    for word in dictionnary.readlines():
        word = word.strip('\n')
        if encPass == crypt(word, salt):
            print('[+] Password Found: ' + word)
            return

def main():
    passFile = open('pass.txt', 'r')
    for line in passFile.readlines():
        if ':' in line:
            user = line.split(':')[0]
            encPass = line.split(':')[1].strip(' ').strip('\n')
            print("[*] Cracking password for user: " + user)
            crackPassword(encPass)

main()
    