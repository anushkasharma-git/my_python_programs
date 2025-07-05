#Python Program for n-th Fibonacci number

def fibonacci():                  #funtion to find fibonacci series
    l=input("enter the length of the series\n")
    if l.isnumeric():                          #checking the validity of input length
        l=int(l)
        n1,n2=input("enter the first two numbers of the series:\n"),input() 
        print(n1,n2,end=",")     
        if n1.isnumeric() and n2.isnumeric():   #checking the validity of input numbers
            n1,n2=int(n1),int(n2)               #typecasting the input from string to int

            for i in range(0,l-2):                #loop to execute the series
                n3=n1+n2
                n1,n2=n2,n3
                print(n3,end=",")               #printing the values of the series
        else:
            print("invalid input")
    else:
        print("invalid input")
fibonacci()

