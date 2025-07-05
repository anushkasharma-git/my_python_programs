#wap to print a dda
l=input("enter the length of the matrix")
b=input("enter the breadth of the matrix")
arr=[][]
print("enter the matrix elements")
if l.isnumeric() and b.isnumeric():
    for i in range(0,int(l)):
        for j in range(0,int(b)-1):
            arr[i][j]=input()
        
        print("\n",arr)
    
    #incomplete