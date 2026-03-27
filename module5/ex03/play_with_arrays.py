#!/usr/bin/env python3
###A Set in Python is used to store a collection of items with the following properties.
####No duplicate elements. If try to insert the same item again, it overwrites previous one.

Original_array = [2, 8, 9, 48, 8, 22, -12, 2]
thisset = set([x+2 for x in Original_array ])
new_set = set([x+2 for x in Original_array if x >5])
##for i in new_array:
  ##      print(i, end=" ")
print ("Original_array: ", Original_array)
print ("set_array: ", thisset)
print ("new_array: ", new_set)