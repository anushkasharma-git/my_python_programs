l=input("enter the length of the list\n")

#exception handling
if l.isnumeric():         
    l=int(l)              
    arr=[]                         
    print("enter array elements\n")

    #adding elements to the list
    for i in range(0,l-1):      
        a=int(input())
        arr.append(a)

    #printing the original list
    print("list: ",arr)

     #left shifting of array by d
    d=input("\nenter the number of left shifts you want\n")
    if d.isnumeric():
        d=int(d)
        
        while (d!=0):
            arr[l]=arr[0]
            for i in range(0,l-1):
                arr[i]=arr[i+1]
            d=d-1
            print("list: ",arr)

        print("\n\nlist: ",arr)


else:
    print("invalid input")  

   




