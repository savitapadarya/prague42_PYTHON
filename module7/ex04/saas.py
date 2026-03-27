#!/usr/bin/env python3
import sys
try:
## len(sys.argv) == 2  is parameter 1 and sys.argv[1].count("z") is counting Z
    if len(sys.argv) ==3:

        print(sys.argv[1])
      
    else : 
       print("None")
except:
    print("Error")
