#!/usr/bin/python

import subprocess

def changeMacAddress(interface, newMac):
    print("[+] Changing Mac address for " + interface + " to " + newMac)

    subprocess.call(["ifconfig",interface,"down"])
    subprocess.call(["ifconfig",interface,"hw","ether",newMac])
    subprocess.call(["ifconfig",interface,"up"])

def main():
    interface = str(input("[+] Enter the interface to change Mac address on: "))
    newMac = input("[+] Enter the new Mac address: ")

    beforeChange = subprocess.check_output(["ifconfig",interface])
    changeMacAddress(interface,newMac)
    afterChange = subprocess.check_output(["ifconfig",interface])
    if beforeChange == afterChange:
        print("[-] Mac address did not get changed")
    else:
        print("[+] Mac address was successfully changed to " + newMac)

main()

