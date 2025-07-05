def add(a,b):
    print(a+b)

a=input("enter first no.:\n")
b=input("enter second no.:\n")
if(a.isnumeric() and b.isnumeric()):
    a=int(a)
    b=int(b)
    add(a,b)
