#!/usr/bin/env python3

Original_array = [2, 8, 9, 48, 8, 22, -12, 2]
new_array = [x+2 for x in Original_array if x > 5]
##for i in new_array:
  ##      print(i, end=" ")
print ("Original_array: ", Original_array)
print ("new_array: ", new_array)