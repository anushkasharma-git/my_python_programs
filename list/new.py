#recursive menu program which 
#either 5X the input or check odd/eve
def func1(junk):
    junk=junk*5
    print(junk)
    executor()

def func2(junk):
    if junk%2!=0:
        print("odd")
        executor()
    else:
        print("even")
        executor()
def inp():
    inp=int(input("enter::"))
    return inp

def executor():
    inpu=inp()
    choice=input("enter choice::")
    if choice=="1":
        func1(inpu)
    elif choice=="2":
        func2(inpu)
    elif choice=="3":
        exit()
executor()
