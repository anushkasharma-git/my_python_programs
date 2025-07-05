#*Weight Conversion Function*: Define a function to convert weight in kilograms to grams, tons, and pounds.

w=input("enter the weight in kg\n")
if w.isdigit():
    w=float(w)
    print("enter the unit into which you want to convert the weight")
    print("press '1' for grams")
    print("press '2' for tonnes")
    print("press '3' for pounds")
    ch=input()
    if ch=='1':
        w=1000*w
        print(f"converted weight is {w}gm")
    elif ch=='2':
        w=w/1000
        print(f"converted weight is {w}tonne")
    elif ch=='3':
        w=2.20462*w
        print(f"converted weight is {w}pounds")
    else:
        print("invalid choice")
else:
    print("invalid input")