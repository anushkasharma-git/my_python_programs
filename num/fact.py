#Program for factorial of a number
print("enter a number")
n=input()
f=1
if n.isnumeric():
    for i in range(1,int(n)+1):
        f=i*f
        f=f*1
    print("factorial is:",f)