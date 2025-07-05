#Python program to count positive and 
#negative numbers in a list

print("number of elements required")
len=int(input())
print("enter the list numbers")
arr=[]
for i in range(0,len):
    a=int(input())
    arr.append(a)
print("the list is:",arr)
for i in range(0,len):
    if arr[i]>0:
        print(f"the number at {i}th index is positive")
    if arr[i]<0:
        print(f"the no. at {i}th index is negative")    
 
