#wap for binary search (second try)

def validity(x):       #function to check validity
    if x.isnumeric():
        x
    else:
        print("invalid input")
        mewo()

    return x

def type_cast(y):      #function to typecast into int
    y=int(y)
    return y

def mewo():
    l=input("enter the length of the list\n")  #array input
    arr=[]
    validity(l)
    if l.isnumeric():
        type_cast(l)
        for i in range(0,int(l)):
            a=input(f"enter element no {i+1}->\t")
            validity(a)
            if a.isnumeric():
                type_cast(a)
                arr=arr+[a]
        print("the list is:",arr)
mewo()



    