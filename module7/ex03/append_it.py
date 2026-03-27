#!/usr/bin/env python3
import sys
try:
## len(sys.argv) == 2  is parameter 1 and sys.argv[1].count("z") is counting Z
    if len(sys.argv) >=2: 
        parameter = sys.argv[1: ] 
        # list of parameter without "ism"
        param = [p for  p  in parameter  if not p.endswith("ism") ]
        ## to print parameter in new line
        for p in param :
            new_parameter = p + "ism" 
            print(new_parameter)
        print()
    else : 
       print("None")
except:
    print("Error")

        