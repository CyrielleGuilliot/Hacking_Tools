#!/usr/bin/python

import socket
import os,sys
import struct
import binascii

sock_created = False
sniffer_socket = 0

def analyze_udp_header(data):
    udp_hdr = struct.unpack("!4H", data[:8])
    src_port = udp_hdr[0]
    dst_port = udp_hdr[1]
    length = udp_hdr[2]
    check_sum = udp_hdr[3]
    data2 = data[8:]

    print("__________________UDP Header__________________")
    print("Source Port: %hu " % src_port)
    print("Destination Port: %hu " % dst_port)
    print("Length: %hu " % length)
    print("Checksum: %hu " % check_sum)

    return data2

def analyze_tcp_header(data):
    tcp_hdr = struct.unpack("!2H2I4H", data[:20])
    src_port = tcp_hdr[0]
    dst_port = tcp_hdr[1]
    seq_num = tcp_hdr[2]
    ack_num = tcp_hdr[3]
    data_offset = tcp_hdr[4] >> 12
    reserved = (tcp_hdr[5] >> 6) & 0x03ff
    flags = (tcp_hdr[4] & 0x003f)
    window_size = tcp_hdr[5]
    check_sum = tcp_hdr[6]
    urg_ptr = tcp_hdr[7]
    data2 = data[20:]

    urg = bool(flags & 0x0020)
    ack = bool(flags & 0x0010)
    psh = bool(flags & 0x0008)
    rst = bool(flags & 0x0004)
    syn = bool(flags & 0x0002)
    fin = bool(flags & 0x0001)

    print("__________________TCP Header__________________")
    print("Source Port: %hu " % src_port)
    print("Destination Port: %hu " % dst_port)
    print("Sequence Number: %u " % seq_num)
    print("Acknowledgment Number: %u " % ack_num)
    print("Data Offset: %hu " % data_offset)
    print("Reserved: %hu " % reserved)
    print("Flags: %hu " % flags)
    print("URG: %d " % urg)
    print("ACK: %d " % ack)
    print("PSH: %d " % psh)
    print("RST: %d " % rst)
    print("SYN: %d " % syn)
    print("FIN: %d " % fin)
    print("Window Size: %hu " % window_size)
    print("Checksum: %hu " % check_sum)
    print("Urgent Pointer: %hu " % urg_ptr)

    return data2

def analyze_ip_header(data):
    ip_hdr = struct.unpack("!6H4s4s", data[:20])
    ver = ip_hdr[0] >> 12
    ihl = (ip_hdr[0] >> 8) & 0x0f
    tos = ip_hdr[0] & 0x00ff
    tot_len = ip_hdr[1]
    id_id = ip_hdr[2]
    flags = ip_hdr[3] >> 13
    frag_off = ip_hdr[3] & 0x1fff
    ip_ttl = ip_hdr[4] >> 8
    proto = ip_hdr[4] & 0x00ff
    check_sum = ip_hdr[5]
    src_address = socket.inet_ntoa(ip_hdr[6])
    dst_address = socket.inet_ntoa(ip_hdr[7])
    data2 = data[20:]

    print("__________________IP Header__________________")
    print("Version: %hu " % ver)
    print("IHL: %hu " % ihl)
    print("TOS: %hu " % tos)
    print("Total Length: %hu " % tot_len)
    print("Identification: %hu " % id_id)
    print("Flags: %hu " % flags)
    print("Fragment Offset: %hu " % frag_off)
    print("TTL: %hu " % ip_ttl)
    print("Protocol: %hu " % proto)
    print("Checksum: %hu " % check_sum)
    print("Source Address: %s " % src_address)
    print("Destination Address: %s " % dst_address)

    if proto == 6:
        tcp_udp = "TCP"
    elif proto == 17:
        tcp_udp = "UDP"
    else:
        tcp_udp = "OTHER"

    return data2, tcp_udp


def analyze_ether_header(data):
    ip_bool = False

    eth_header = struct.unpack("!6s6sH", data[:14])
    dest_mac = binascii.hexlify(eth_header[0]).decode()
    src_mac = binascii.hexlify(eth_header[1]).decode()
    proto = eth_header[2] >> 8
    data = data[14:]
    print("______________Ethernet Header______________")
    print("Destination MAC: %s:%s:%s:%s:%s:%s " % (dest_mac[0:2], dest_mac[2:4], dest_mac[4:6], dest_mac[6:8], dest_mac[8:10], dest_mac[10:12]))
    print("Source MAC: %s:%s:%s:%s:%s:%s " % (src_mac[0:2], src_mac[2:4], src_mac[4:6], src_mac[6:8], src_mac[8:10], src_mac[10:12]))
    print("Protocol: %hu " % proto)
    if proto == 0x08:
        ip_bool = True
    return data, ip_bool

def main():
    global sock_created
    global sniffer_socket

    if sock_created == False:
        sniffer_socket = socket.socket(socket.PF_PACKET, socket.SOCK_RAW, socket.htons(0x0003))
        sock_created = True

    data_recv = sniffer_socket.recv(2048)
    os.system('clear')

    data_recv, ip_bool = analyze_ether_header(data_recv)
    if ip_bool:
        data_recv, tcp_udp = analyze_ip_header(data_recv)
    else:
        return

    if tcp_udp == "TCP":
        analyze_tcp_header(data_recv)
    elif tcp_udp == "UDP":
        analyze_udp_header(data_recv)
    else:
        return

while True:
    main()