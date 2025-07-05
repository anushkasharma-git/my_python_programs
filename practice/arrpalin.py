'''print("enter the number of elements required")
len=int(input())
print("enter the array elements")
arr=[]
for i in range(0,len):
    a=input()
    arr.append(a)
print("the array is:",arr)
for i in range(0,(len-1)):
    if arr[i]==arr[(len-1-i)]:
       ctr=ctr+1
print("palindrome")'''

print("enter the number of elements required")
len=int(input())

print("enter the array elements")
arr=[]
ctr=0

for i in range(0,len):
    a=input()
    arr.append(a)

print("the array is:",arr)

for i in range(0,(len)):
    if arr[i]==arr[(len-1-i)]:
       ctr=ctr+1
if len%2==0:
    if ctr==len//2:
        print("palindrome")
else:
        if ctr==len-1//2:
         print("palindrome")