#Python | Count occurrences of an element in a list

print("enter the no. of required list elements")
len=int(input())
ctr=0
arr=[]
print("enter the list elements")
for i in range(0,len):
    a=input()
    arr.append(a)
print("the list is:",arr)


def occurrrence():
    n=input("enter the number to be searched\n")
    
    n=int(n)
    c=0
    for j in range(0,len):
        if int(arr[j])==n:
            c=c+1        
    print(f"{n} has occurred {c} times in this list")
      

occurrrence()

             