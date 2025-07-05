#wap to identify if a plant is bush, herb or tree
print("Enter the length, breadth and height of the plant")
l=float(input())
b=float(input())
h=float(input())
if (l>0.01 & l<=1.0) & (b>0.001 & b<0.03) & (h>0.02 & h<2.0):
    print("it is a herb")
elif (l>=1 & l<6) & (b>1 & b<6) & (h>1 & h<6):
    print("it is a bush")
elif (l>=5 & l<=100) & (b>=0.3 & b<=10) & (h>=5 & h<=100):
    print("it is a tree")
else:
     print("invalid input")


     #incomplete