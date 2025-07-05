#Python program to find N largest elements from a list
#[1,2,3,4]->n=2->[3,4]

def sort_list(arr1):
    for i in range(0,l):
        for j in range(0,(l-1)):
            if int(arr1[j])>=int(arr1[j+1]):
                arr1[j],arr1[j+1]=arr1[j+1],arr1[j]
            else:
                arr1[j],arr1[j+1]=arr1[j],arr1[j+1]
            print(arr)
    print("sorted list is:",arr1)
    return arr1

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

sort_list(arr)

def n_largest():
    arr_large=[]
    n=input("enter the number of largest numbers you want from the list\n")
    if n.isnumeric():
        n=int(n)
        for j in range(0,n):
            arr_large.append(arr[l-j])
        print(f"{n} largest elements from the list are::",arr_large)
    else:
        print("invalid input")

n_largest()


    



