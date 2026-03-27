x = int(input("Please tell me your age: "))
print (f"You are currently {x} years old. \n") 
i = 10
while True:
    print (f"In {i} years, you'll be {i+x} years old. \n")
    if i == 30:
        break
    i+=10