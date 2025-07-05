l=input("enter the length of the list")
if l.isnumeric():
    l=int(l)
    arr=[]
    print("enter array elements")
    for i in range(0,l):
        a=int(input())
        arr.append(a)
    print("list: ",arr)

