#wap for binary search (turns out its not binary search)
l=input("enter the length of the list\n")
arr,min=[],0
if l.isnumeric():
    for i in range(0,int(l)): #list input
        print(f"enter element no. {i+1} ->\t",end="")
        a=input()
        if a.isnumeric():
           arr=arr+[a]
        else:
            print("invalid input")
    print("the list is:\n",arr)
    for j in range(0,int(l)):
            for i in range(0,int(l)-1):
                if int(arr[i])>int(arr[i+1]):
                    t=arr[i]  
                    arr[i]=arr[i+1]
                    arr[i+1]=t
    print("sorted list:",arr)
    n=input("enter the number to be searched\n")
    if n.isnumeric():
        half=int(l)/2
        mid=arr[int(half)]
        if int(n)<int(mid):
            for i in range(0,int(mid)-1):
                if int(arr[i])==int(n):
                    print(f"{n} is found at index no. {i}")
        elif int(n)>int(mid):
            for i in range(int(mid)+1,int(l)):
                if int(arr[i])==int(n):
                    print(f"{n} is found at index no.{i}")
        elif int(n)==int(mid):
            print(f"{n} is found at index no. {int(half)}")
        else:
            print("the entered no. is not in the list")
    else:
        print("invalid input")
else:
    print("invalid input")

#incomplete
        







