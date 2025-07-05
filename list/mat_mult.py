#matrix multiplication
def mat_mult():
    def mat_inp():
        print("enter the number of rows and columns:")
        r=input("row: ")
        c=input("columns: ")
        mat=[]
        try:
            r,c=int(r),int(c)
            for i in range(r):
                row=[]
                for j in range(c):
                    a=input(f"enter {i},{j} element:")
                    try:
                        a=int(a)
                        row.append(a)
                    except:
                        print("invalid input")
                mat.append(row)
        except:
            print("invalid input")
        for i in range(r):
            for j in range(c):
                print(mat[i][j],end="  ")
            print()  
    print("enter credentials for matrix 1:")
    mat1=mat_inp()
    print("enter credentials for matrix 2:")
    mat2=mat_inp()
    print("enter your choice:")
    print("press 1 for multiplication of matrix\n2 for addition\n3 for substraction")
    ch=input()
    if ch=='1':
        for i in range()


mat_mult()

