num = input("Give me a number:" )
def check_is_float(num):
    try:
        value = float(num)
        if value % 1 == 0:
         print("This number is an integer")
        else:
            print("this number is decimal")
    
    except ValueError:
        print("Invalid input, please enter a number.")
check_is_float(num)
