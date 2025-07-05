#*Circular Shift Function*: Write a function to circularly shift three variables' values to the right.

def main():
    
    x=input("enter x:")
    y=input("enter y:")
    z=input("enter z:")

    if x.isnumeric() & y.isnumeric() & z.isnumeric():
        x,y,z=int(x),int(y),int(z)

        def circular_shift(x,y,z):
            x1=y
            y1=z
            z1=x
            print("after circular shift the values are:")
            print(f"x:{x1}\ny:{y1}\nz:{z1}")
            

    circular_shift(x,y,z)
main()


