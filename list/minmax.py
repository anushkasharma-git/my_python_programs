#find max and min number in the list

print("enter the lenght of list")
l=input()
max=0
min=float('inf')
if l.isnumeric():
    arr=[]
    print("enter the list elements")
    for i in range(0,int(l)):
        a=input()
        arr.append(a)
    print("the list is:",arr)
    print("and")
    for i in range(0,int(l)):
        if int(arr[i])>int(max):
            max=arr[i]
    print("the greatest number in the list is",max)
    for i in range(0,int(l)):
        if float(arr[i])<float(min):
            min=arr[i]
    print("the lowest number in the list is:",min)
