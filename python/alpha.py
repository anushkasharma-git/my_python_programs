# def  function1():
#     a=int(input())
#     if a>50:
#         print("bhot bada")
#     else:
#         print("eh")
#     function1()
# function1()

#addition of list o nos



# n=int(input("enter the no. of digits"))
# s=0
# for i in n:
#     i=int(input())
#     if i.isdigit():
#        i=i+s
#     else:
#         print("invalid input")




#prime inp or not
#n=int(input("enter an integer"))

def prime():
    c=0
    n=input("enter:")
    if n.isdigit():
        n=int(n)
    else:
        print("not valid input")
        prime()
    for i in range(1,n+1):
        r=n%i
        if r==0:
            c=c+1
    if c==2:
        print("prime no.")
        prime()
    else:
        print("not prime")
        prime()
prime()

#wap to print min and max no. in a 
#user defined array
'''a=list(input())'''
 #addition of two numbers
a=5
b=12
print(a+b)