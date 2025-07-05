#wap to Split the array and add the first part to the end
l=input("enter the length of the list\n")
if l.isnumeric():
    print("entr the list elements")
    arr,arr1,arr2=[],[],[]
    for i in range(0,int(l)):
        print("enter element no.",i)
        a=input()
        if a.isnumeric():
            arr=arr+[a]
        else:
            print("invalid input")
    print("the list is:",arr)
    mid=int(l)/2
    for i in range(0,int(mid)):
        arr1.append(arr[i])    
    print("first half of the list is:",arr1)
    for i in range(int(mid),int(l)):
        arr2.append(arr[i])
    print("second half of the list is:",arr2)
    print("new list is:",arr2+arr1)
    input(f"{l}")
else:
    print("invalid input")


