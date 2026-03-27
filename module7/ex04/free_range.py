#!/usr/bin/env python3

#!/usr/bin/env python3
import sys

try:
    if len(sys.argv) == 3:
        start = int(sys.argv[1])
        end = int(sys.argv[2])

        if start < end:
            for i in range(start, end +1):
                print(i, end=" ")
        else:
            print("None")
    else:
        print("None")

except ValueError:
    print("Error")