#Paper of size A0 has dimensions 1189 mm x 841 mm. Each subsequent size A(n) is defined as A(n-1) 
#cut in half, parallel to its shorter sides. Thus, paper of size A1 would have dimensions
# 841 mm x 594 mm. Write a program to calculate and print paper sizes A0, A1, A2, ... A8.

#a0={ "len" : 1189 , "bred" : 841 }
a0len,a0bred=1189,841
size=input("enter size for A0 to A8 as 0 to 8 respectively")
if size.isnumeric() :
    size=int(size)
    if 0<=int(size)<=8 and size%1==0:
        print("",end="")
    else:
        print("invalid")
        exit()
for i in range(size):
    if a0len>a0bred:
        a0len=a0len//2
    else:
        a0bred=a0bred//2
print(f"size of the sheet A{size} sheet is {a0len}mm by {a0bred}mm")
#beadth, lenght = lenght // 2, breadth