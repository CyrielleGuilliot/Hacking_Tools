#!/usr/bin/python

import hashlib

hashValue = input("[*] Enter the hash value: ")
hashObj1 = hashlib.md5()
hashObj1.update(hashValue.encode())
print(hashObj1.hexdigest())

hashObj2 = hashlib.sha1()
hashObj2.update(hashValue.encode())
print(hashObj2.hexdigest())

hashObj3 = hashlib.sha224()
hashObj3.update(hashValue.encode())
print(hashObj3.hexdigest())

hashObj4 = hashlib.sha256()
hashObj4.update(hashValue.encode())
print(hashObj4.hexdigest())

hashObj5 = hashlib.sha512()
hashObj5.update(hashValue.encode())
print(hashObj5.hexdigest())