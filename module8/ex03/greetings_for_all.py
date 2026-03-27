#!/usr/bin/env python3
#!/usr/bin/env python3
##It takes one parameter: name.
##If no argument is provided, it defaults to "noble stranger".
def greetings(name="noble stranger"):     
    if not isinstance(name, str): ## Checks whether name is a string.
        print("Error: It was not a Name.")
        return
    print(f"Hello, {name}!")

# Example usage (since the program takes no parameters)
if __name__ == "__main__":
    greetings('Alexandra') ## passing some value in function
    greetings('Wil')
    greetings()
    greetings(42)              # Invalid (non-string)