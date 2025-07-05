#wap to add the 3rd lowest and 2nd largest element of an array
print("enter the length of the list")
l=input()
if l.isnumeric():
    arr=[]
    print("enter the list elements")
    for i in range(0,int(l)):
        a=int(input())
        arr.append(a)
    print("the list is",arr)
    for j in range(0,int(l)):
        for i in range(0,int(l)-1):
            if arr[i]>arr[i+1]:
                t=arr[i] 
                arr[i]=arr[i+1]
                arr[i+1]=t
    print("the sorted list is",arr)
    s=arr[2]+arr[int(l)-2]
    print("the sum of 2nd largesr and 3rd lowest element is:",s)
else:
    print("invalid input")

#proud

