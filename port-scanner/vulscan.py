#!/usr/bin/python

import socket
import os
import sys

def retBanner(ip, port):
    try:
        socket.setdefaulttimeout(2)
        s = socket.socket()
        s.connect((ip, port))
        banner = s.recv(1024)
        return banner.decode(errors="ignore")
    except:
        return

def checkVulns(banner, filename):
    f = open(filename, 'r')
    for line in f.readlines():
        if line.strip('\n') in banner:
            print("[+] Server is vulnerable: " + line.strip('\n'))


def main():
    if len(sys.argv) == 2:
        filename = sys.argv[1]
        if not os.path.isfile(filename):
            print("[-] " + filename + " does not exist.")
            exit(0)
        if not os.access(filename, os.R_OK):
            print("[-] " + filename + " access denied.")
            exit(0)

    else:
        print("[-] Usage: " + sys.argv[0] + " <vuln filename>")
        exit(0)

    portlist = [21, 22, 23, 25, 80, 110, 135, 139, 143, 443, 445, 993, 995, 1723, 3306, 3389, 5900, 8080]
    for x in range (128, 130):
        ip = "192.168.1." + str(x)
        for port in portlist:
            banner = retBanner(ip, port)
            if banner:
                print("[+] " + ip + "/" + str(port) + " : " + banner.strip('/n'))
                checkVulns(banner, filename)

main()