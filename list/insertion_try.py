#insertion sort trial 1

l=input("enter the length of the list\n")
if l.isnumeric():
    arr=[]
    l=int(l)
    for i in range(0,l):
        a=input(f"enter element no.{i+1}\t")
        if a.isnumeric():
            arr=arr+[a]
        else:
            print("invalid input")
    print("the list is:",arr)
else:
    print("invalid input")


l=int(l)
for i in range(0,l-1):
    if int(arr[i])>int(arr[i+1]):
        for j in range(0,i+1):
            if int(arr[j])>int(arr[j+1]):
                arr[j],arr[j+1]=arr[j+1],arr[j]
                print(arr)
print(arr)





