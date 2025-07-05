#Sum of number digits in List

print("enter the length of the list")
arr=[]
len=int(input(""))
s=0
print("enter the list elements")
for i in range(0,len):
    a=input()
    arr.append(a)
print("the list is:",arr)
for i in range(0,len):
    s=int(arr[i])+int(s)
    print(s)
print("sum of the elements is:",s)

    