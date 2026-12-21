#!/usr/bin/env python3
# md5 of what the kit touches in the page: the DATA_G5 block and the <noscript> piece list (not the page's code)
import sys, re, hashlib
t = open(sys.argv[1], encoding='utf-8').read()
a = re.search(r'const DATA_G5 = \[.*?\n\];', t, re.S).group(0)
b = re.search(r'<h2>List A .*?</noscript>', t, re.S).group(0)
print(hashlib.md5((a + '\n' + b).encode()).hexdigest())
