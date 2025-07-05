# Angle is taken as input from keyboard. Write a program to calculate 
# the trigonometric ratios (sin, cos, tan, cosec, sec, cot) of the angle.

import math
def trigo_ratio():
    a=input("enter the angle in degree: ")
    try:
        a=int(a)
        print("enter your choice:")
        print("1:sin\n2:cos\n3:tan\n4:cosec\n5:sec\n6:cot")
        ch=input()
        try:
            ch=int(ch)
            a=math.radians(a)
            if ch==1:
                sin=math.sin(a)
                print(sin)
            elif ch==2:
                cos=math.cos(a)
                print(cos)
            elif ch==3:
                tan=math.tan(a)
                print(tan)
            elif ch==4:
                cosec=math.asin(a)
                print(cosec)
            elif ch==5:
                sec=math.acos(a)
                print(sec)
            elif ch==6:
                cot=math.atan(a)
                print(cot)
            else:
                print("invalid choice")
        except Exception as e:
            print(e)
    except Exception as e:print(e)
trigo_ratio()