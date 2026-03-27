#!/usr/bin/env python3

  #def __init__(Hello, name):
   # Hello.name = name

def find_the_redheads(pair):
     last_item = "red"
     key, value = pair
     if value == last_item:
          return True
     else:
          return False

dupont_family = {
        "florian": "red",
        "marie": "blond",
        "virginie": "brunette",
        "david": "red",
        "franck": "red"
}
filter_red_name= filter(find_the_redheads,dupont_family.items())
list_of_name = [first for first, _ in filter_red_name]
print(list_of_name)
      


