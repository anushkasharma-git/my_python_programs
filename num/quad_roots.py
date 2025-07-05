# Write a program to find the roots of a quadratic equation of the form 
# ax^2 + bx + c = 0, where a, b, and c are entered by the user. The roots
#  are given by the formula: - x1 = (-b + sqrt(b^2 - 4ac)) / 2a - x2 = 
# (-b - sqrt(b^2 - 4ac)) / 2a The program should also account for 
# complex roots and display appropriate messages if the roots are real 
# or complex.
import math
def roots():
    print("enter the parameters of the quadratic equation:")
    a,b,c=input("a: "),input("b: "),input("c: ")
    #try:
    a,b,c=float(a),float(b),float(c)
    x1=(-b+math.sqrt((math.pow(b,2))-(4*a*c)))/(2*a)
    x2=(-b-math.sqrt((math.pow(b,2))-(4*a*c)))/(2*a)
    d=(b*b)-(4*a*c)
    print(f"{x1},{x2},{d}")
    if d>0:
        print(f"you have 2 real solutions:\n{x1} and {x2}")
    elif d<0:
        print(f"you have 2 imaginary solutions:\n{x1} and {x2}")
    else:
        print(f"you have 1 real solution:\n{x1}")
    print("__________________________\n")
#except:
    print("enter valid values")
    roots()
roots()