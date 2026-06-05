#!/usr/bin/python

import ftplib

def anonLogin(hostname):
    try:
        ftp = ftplib.FTP(hostname)
        ftp.login('anonymous', 'anonymous')
        print('[+] ' + str(hostname) + ' FTP Anonymous Login Succeeded')
        ftp.quit()
        return True
    except Exception as e:
        print('[-] ' + str(hostname) + ' FTP Anonymous Login Failed')
        return False

host = input('Enter Host IP to target: ')
anonLogin(host)