print("enter a number")
n=input()
c=0
if n.isnumeric():
    print("the prime numbers are:")
    for i in range(1,int(n)+1):
        for j in range(1,i+1):
            r=i%j
            if r==0:
               c=c+1
        if c==2:        
           print(i) 
        c=0     
else:
    print("invalid input")
    








    
    