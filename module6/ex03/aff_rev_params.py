#!/usr/bin/env python3
import sys
if len(sys.argv) <= 2: 
   print(None) 
   #print (len(sys.argv))
else:    
    para = sys.argv[1:] ## Get all arguments except the script name
    para.reverse()   # Reverse the list of arguments
    # Print each argument followed by a newline
    for arg in para:
        print(arg)

    