#!/usr/bin/env python3
import sys
user_input = input("What was the parameter?  ")
if len(sys.argv) !=2: 
    print(None) 
elif sys.argv[1] == user_input:
    print("Good job!")
else:
    print("Nope, sorry...")