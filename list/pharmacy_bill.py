#wap to print the total bill
n=input("enter the number of medicines")
if n.isnumeric():
    print("enter the prices of the medicines")
    arr=[]
    s=0
    for i in range(0,int(n)):
        p=(input())

        arr.append(p)
    for i in range(0,int(n)):
        s=s+float(arr[i])
    print("total bill is:",s)
    print(arr)
else:
    print("invalid input")
