from typing import List
def isSubset(a1: List[int] and a2: List[int])-> bool:   
    if len(a1)>len(a2):
        for i in range(0,len(a1)):
            for j in range(0,len(a2)):
                if a1[i]==a2[j]:
                    c=c+1
        if c==len(a2):
            print(f"a2:{a2}\nis a subset of a1")
        else:
            print(f"a2:{a2}\nis not a subset of a1")
    if len(a2)>len(a1):
        a1,a2=a2,a1
        for i in range(0,len(a1)):
            for j in range(0,len(a2)):
                if a1[i]==a2[j]:
                    c=c+1
        if c==len(a2):
            print(f"a1:{a2}\nis a subset of a1")
        else:
            print(f"a1:{a2}\nis not a subset of a1")
    return set(a1).issubset(set(a2))

def arrinp():
    print("enter the length of the list")
    l=input()
    if l.isnumeric():
        arr=[]
        print("enter the list elements")
        for i in range(0,int(l)):
            a=int(input())
            arr.append(a)
        print("the list is",arr)
arr1=arrinp()
arr2=arrinp()
isSubset(arr1,arr2)