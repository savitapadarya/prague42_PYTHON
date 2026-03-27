#!/usr/bin/env python3
import sys
def shink(word):
    print(word[:8]) # it will print value till 8 charector
def enlarge(word):
    i = 8 - len(word)
    print(word,"z"*i, sep="")
#value = len(word)
for word in sys.argv[1:]:
    if len(word) > 8:
        shink(word)
    elif len(word):
        enlarge(word)
    else:
        print (word)
