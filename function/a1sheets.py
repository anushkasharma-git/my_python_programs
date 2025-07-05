n=input("enter the sheet number:")
l=1189
b=841
n=int(n)
for i in range(0,n):
    l=l/2
    t=b
    b=l
    l=t
print(f"the dimentions of A{n} sheet are {int(l)} X {int(b)}")