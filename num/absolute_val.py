# Write a program to find the absolute value of a number entered
#  through the keyboard.
def abs_val():
    n=input("enter a number: ")
    try:
        n=float(n)
        if n<0:
            n=n*(-1)
            print(f"absolute value: {n}")
        else:
            print(f"absolute value: {n}")
    except Exception as e:
        print(e)
abs_val()