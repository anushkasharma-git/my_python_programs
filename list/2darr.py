def tdarr():
    print("enter the number of rows and columns of the array:\n")
    r=input("rows:\n")
    c,arr=input("columns:\n"),[]
    column=[]
    try:
        r,c=int(r),int(c)
        for i in range(0,r):
            row=[]
            for j in range(0,c):
                a=input(f"enter {i},{j} element : ")
                try:
                    a=int(a)
                    row.append(a)
                except:
                    print("invalid input")
            column.append(row)
        for i in range(0,r):
            for j in range(0,c):
                print(column[i][j],end="  ")
            print()
    except:
        print("invalid input")

    tdarr()
tdarr()

                


    