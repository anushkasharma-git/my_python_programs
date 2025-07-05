#*Triangle Operations Functions*: Define functions to compute distance between points, triangle area, and point position in a triangle.

import math
print("enter the points of a triangle")

x1=input("x1:\t")
y1=input("y1:\t")
x2=input("x2:\t")
y2=input("y2:\t")
x3=input("x3:\t")
y3=input("y3:\t")

if x1.isdigit() & y1.isdigit() & x2.isdigit() & y2.isdigit() & x3.isdigit() & y3.isdigit():
    x1,y1,x2,y2,x3,y3=int(x1),int(y1),int(x2),int(y2),int(x3),int(y3)
    
    d1= math.sqrt(((x2-x1)**2)+((y2-y1)**2))
    print(f"dist bet point 1&2 is:{d1}")
    d2= math.sqrt(((x3-x1)**2)+((y3-y1)**2))
    print(f"dist bet point 1&2 is:{d2}")
    d3=math.sqrt(((x3-x2)**2)+((y3-y2)**2))
    print(f"dist bet point 1&2 is:{d3}")

    area=0.5*abs(x1*(y2-y3)+x2*(y3-y1)+x3*(y1-y2))
    print(f"area= {area}sq units")

#INCOMPLETE
