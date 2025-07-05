#Program to print ASCII Value of a character

def ascii_value():
    c=input("ehnter a character\n")
    if c.islower() or c.isupper():
        a_v=ord(c)
        print(f"ASCII value of {c} is {a_v}")
    else:
        print("invalid input")
    
ascii_value()


