#selection sort try 1

l=input("enter the length of the list")
if l.isnumeric():
    l=int(l)
    arr=[]
    for i in range(0,l):
       
            a=input(f"enter element no.{i+1}\n")
            if a.isnumeric():
                a=int(a)
                arr.append(a)
            else:
                print("invalid input")
    print("the list is",arr)
else:
     print("invalid input")

def selection_sort(arr1):
     for i in range(0,l-1):
        s=arr1[:i]
        u=arr1[i:l]
        print("u=",u)
        for j in range(i+1,l+1):
            if int(u[j])>int(u[j+1]):
                min=u[j+1]
                print("min=",min)
        if int(u[0])>int(min):
             u[0],min=min,u[0]
     print(s,u)
     return arr1

selection_sort(arr)

                
            


    



