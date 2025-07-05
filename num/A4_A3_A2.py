#Paper of size A0 has dimensions 1189 mm x 841 mm. Each subsequent size A(n) is defined as A(n-1) cut in half, parallel to its shorter sides. Thus, paper of size A1 would have dimensions 841 mm x 594 mm. Write a program to calculate and print paper sizes A0, A1, A2, ... A8.
 
def sheets():
    n=input("enter the type of sheet whose dimentions you want to know:\nA")
    l=1189
    b=841
    try:
        n=int(n)
        
        if  int(n)>=0:        
            for i in range(0,n):
                
                l=l/2
                t=b
                b=l
                l=t
                                
            print(f"the dimentions of A{n} sheet are {int(l)} X {int(b)}")
        else:
            print("enter a positiv integer")
    except Exception as e:
        print(e)
    sheets()

sheets()