#!/usr/bin/env python3
import sys

if len(sys.argv) == 1: 
    print(None) 
else:
    parameter = sys.argv[1:] ## Get all arguments except the script name
    lenght = len(parameter)
    print ("parameter : ", lenght )
    for i in parameter:
     #  sys.argv[i] = len (sys.argv[i])
       print ( f"{i}:{len(i)}")

    