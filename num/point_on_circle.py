#Given the coordinates (x, y) of the center of a circle and 
# its radius, write a program that will determine whether 
# a point lies inside the circle, on the circle, or outside
#  the circle. (Hint: Use sqrt() and pow() functions)
import math
def point_in_circle():
    print("enter the coordinates (x,y) of the center of a circle")
    x=input("x: ")
    y=input("y: ")
    r=input("enter its radius: ")
    print("enter the coordinates of a point")
    x1=input("x1: ")
    y=input("y1: ")
    try:
        x=float(x)
        y=float(y)
        r=float(r)
        x1=float(x1)
        y1=float(y1)
        d=math.sqrt((pow(x1-x),2)+(pow(y1-y),2))
        if d>r:
            print("outside")
        elif d<r:
            print("inside")
        else:
            print("on")
    except:
        print("kindly give numeric input")
    point_in_circle()
point_in_circle()
        