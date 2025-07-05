def tdarr():
    print("enter the number of rows and columns:")
    r=input("rows: ")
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
    tdarr()
tdarr()
