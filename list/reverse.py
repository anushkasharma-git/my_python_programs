#reverse the array

print("enter the no. of elements required")
len=int(input())
print("enter the list elements")
arr=[]
new=[]
lenn=len-1
for i in range(0,len):
   a=int(input())
   arr.append(a)
print("the list is:",arr)
for i in range (0,len):
   b=arr[lenn-i]
   new.append(b)
print("reversed list is:",new)



