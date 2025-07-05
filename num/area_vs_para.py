#Given the length and breadth of a rectangle, write a program to
#find whether the area of the rectangle is greater than its 
#perimeter. For example, the area of the rectangle with 
#length = 5 and breadth = 4 is greater than its perimeter.
def compare():
    l=input("enter length of the rectangle: ")
    b=input("enter breadth of the rectangle: ")
    try:
        l,b=float(l),float(b)
        ar=l*b
        p=2*(l+b)
        if p>ar:
            print(f"parameter: {p} is greater than area: {ar}")
        else:
            print(f"area: {ar} is greater than parameter: {p}")
    except Exception as e:
        print(e)
compare()