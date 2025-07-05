#Python Program to check Armstrong Number
#153 = 1*1*1 + 5*5*5 + 3*3*3

def armstrong():
    n1=input("enter the number:\n")
    n=n1
    if n.isnumeric():     #checking if the inout is a string or an integer
        c=0
        n=int(n)
        

        while n!=0:      #loop to calculate no. of digits in a no.
            r=n%10
            c=c+1
            n=n/10
            n=int(n)
        print(f"it is a {c} digit no.")
    else:
        print("invalid input")


    m,n,r=0,n1,0
    for i in range(0,c):    #loop to check if the input no. is armstrong
        r=int(n)%10
        m=(int(r)**c)+m         #condition for armstrong no.
        n=int(n)/10
    if int(m)==int(n1):
        print(f"{n1} is an armstrong no.")
    else:
        print(f"{n1} is not an armstrong no.")

armstrong()

        