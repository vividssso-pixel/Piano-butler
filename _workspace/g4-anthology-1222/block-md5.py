#!/usr/bin/env python3
# md5 of what the kit touches in the page: the DATA_G4 block only (not the page's code)
import sys, re, hashlib
t = open(sys.argv[1], encoding='utf-8').read()
print(hashlib.md5(re.search(r'const DATA_G4 = \[.*?\n\];', t, re.S).group(0).encode()).hexdigest())
