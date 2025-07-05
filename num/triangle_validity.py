#Write a program to check whether a triangle is valid or not, if
#three angles of the triangle are entered through the keyboard.
#A triangle is valid if the sum of all the three angles is equal 
# to 180 degrees.

def tri_val():
    print("enter the angles:")
    a=input("a: ")
    b=input("b: ")
    c=input("c: ")
    try:
        a,b,c=float(a),float(b),float(c)
        if (a+b+c)==180 & a>0.0&b>0.0&c>0.0&a<180.0&b<180.0&c<180.0:
            print("its a triangle")
        else:
            print("not a triangle")
    except Exception as e:
        print(e)

tri_val()
