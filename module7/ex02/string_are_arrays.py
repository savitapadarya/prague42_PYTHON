#!/usr/bin/env python3
import sys

try:
## len(sys.argv) == 2  is parameter 1 and sys.argv[1].count("z") is counting Z
    if len(sys.argv) == 2 and sys.argv[1].count("z") !=0: 
        for item in range(sys.argv[1].count("z")):
            print("z",end="")
        print()
    else : 
       print("None")
except:
    print("Error")

        
    

    