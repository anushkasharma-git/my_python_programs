# Write a program to receive a Cartesian coordinate (x, y) of a point and 
#convert them into polar coordinates (r, θ). Hint: r = sqrt(x^2 + y^2) and θ = tan^-1(y/x)

import math

def cartesian_to_polar():

    print("enter the cartesian coordinates of a point:")
    x=input("enter x:\t")
    y=input("enter y:\t")

    try:
        x,y=int(x),int(y)
        r=math.sqrt((x*x)+(y*y))
        theta=(math.atan(y/x))        
        print(f"polar coordinates are: {float(r)},{float(theta)}")

    except Exception as e:
        print(e)

cartesian_to_polar()
    