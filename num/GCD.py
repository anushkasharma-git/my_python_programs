# Write a program to find the greatest common divisor (GCD) of two 
# numbers using the Euclidean algorithm. HCF
def GCD():
    n1,n2=input("enter first number: "),input("enter second number: ")
    arr,c=[],0
    try:
        n1,n2=int(n1),int(n2)
        if n2>n1:
            n1,n2=n2,n1
        for i in range(2,n1+2):
            c=0            
            for j in range(1,n1):
                
                if i%j==0:
                    c=c+1           
                      
            if c==2:
                arr.append(i)
        print(arr)

    except Exception as e:
        print(e)
    GCD()
GCD()
                
#INCOMPLETE