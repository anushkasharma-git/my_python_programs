# Given three points (x1, y1), (x2, y2), and (x3, y3), 
# write a program to check if the three points fall on one
#  straight line.
def coll_points():
    print("enter coordinates of 3 points")
    x1,y1,x2=input("x1:"),input("y1:"),input("x2:")
    y2,x3,y3=input("y2:"),input("x3:"),input("y3:")
    try:
        x1,y1,x2,y2,x3,y3=int(x1),int(y1),int(x2),int(y2),int(x3),int(y3)
        ab=(y2-y1)/(x2-x1)
        bc=(y3-y2)/(x3-x2)
        ca=(y3-y1)/(x3-x1)
        if ab==bc==ca:
            print("collinear")
        else:
            print("not collinear")
    except:
        print("invalid")
coll_points()              

