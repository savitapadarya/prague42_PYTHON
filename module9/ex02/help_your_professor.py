#!/usr/bin/env python3
import statistics
class_3B = {
"marine": 18,
"jean": 15,
"coline": 8,
"luc": 9
}
class_3C = {
"quentin": 17,
"julie": 15,
"marc": 8,
"stephanie": 13
}
average_class_3B = statistics.mean(list(class_3B.values()))
average_class_3C = statistics.mean(list(class_3C.values())) 
print(f"Average for class 3B: {average_class_3B}")
print(f"Average for class 3C: {average_class_3C}")


      


