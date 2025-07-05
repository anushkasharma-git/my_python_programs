#take a string from the user and remove the spaces 

print("enter a string")
str=input()
str=str+" "
str1=""
c=0
n=0
len=len(str)
for i in range(0,len):
    if str[i]==" ":
       str1=str1+str[n:(i)]
       n=i+1

print("the new string is:",str1)  
