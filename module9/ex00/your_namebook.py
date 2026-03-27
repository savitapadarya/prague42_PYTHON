#!/usr/bin/env python3

  #def __init__(Hello, name):
   # Hello.name = name

def array_of_names():
    persons = {
    "jean": "valjean",
    "grace": "hopper",
    "xavier": "niel",
    "fifi": "brindacier"
    }
    for fisrt, last in persons.items():
        print(fisrt.capitalize(), last.capitalize())
array_of_names()