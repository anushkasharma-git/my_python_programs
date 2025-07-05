#clear a list in Python

l=input("enter the length of the list\n")
if l.isnumeric():
    l=int(l)
    arr=[]
    for i in range(0,l):
        a=input(f"enter element no.{i+1}->")
        if a.isnumeric():
            arr=arr+[a]
        else:
            print("invalid input")
else:
    print("invalid input")
print("the list is:",arr)

for i in range(0,l):
    new_arr=arr.pop(i)
print("cleared list is",new_arr)