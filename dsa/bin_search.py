def sort_list(arr1):
    l=int(len(arr1))
    for i in range(0,l):
        for j in range(0,l-1):
            if int(arr1[j])>int(arr1[j+1]):
                arr1[j],arr1[j+1]=arr1[j+1],arr1[j]
            else:
                arr1[j],arr1[j+1]=arr1[j],arr1[j+1]
    print("sorted list:",arr1)
    return arr1

def bin_search(arr2):
    
    l=len(arr2)
    l=int(l)
    m_i=l/2     #m_i stands for middle index
    m_i=int(m_i)
    n=input("enter the number to be searche\n")
    if n.isnumeric():
        n=int(n)
        for i in range(0,l):
            m_i=int(m_i)

            if int(arr2[m_i])<n:
                
                m_i=(m_i+(l-1))/2
            elif int(arr2[m_i])>n:
                
                m_i=m_i/2
            elif int(arr2[m_i])==n:
                
                print(f"{n} is found at position {m_i +1}")
                executor()
            
        print("element not in the list")
        executor()
    else:
        print("invalid input")
        executor()
    return arr2


def arr_input():
    #whilee loop
    arr=[]
    l=input("x---x---x---x---x---x---x---x\n\nenter the length of the list\n")
    if l.isnumeric():
        l=int(l)
        for i in range(0,l):
            print(f"enter element no.{i+1}->",end="")
            a=input()
            if a.isnumeric():
                a=int(a)
                arr=arr+[a] 
            else:
                print("invalid input")
        print("the list is:\n",arr)
    return arr

def executor():
    arr=arr_input()
    sort_list(arr)
    bin_search(arr)
executor()

#incomplete try using while loop also


