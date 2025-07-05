#q no. 40
def character_frequency_in_string():
    s=input("enter a word of your choice: ")
    ctr=0
    try:
        s=str(s)
        for i in range(0,len(s)+1):
            c1=s[i]
            for j in range(0,len(s)):
                c2=s[j+1]
                if c1==c2 and c1!="":
                    ctr+=1
            
            if ctr>1:
                print(f"{s[i]} has occurred more than one time in the string")
                print(f"frequency of {s[i]}={ctr}")
            else:
                print(f"{s[i]} has occurred once")
            ctr=0
    except Exception as e:
        print(e)
    character_frequency_in_string()
character_frequency_in_string()

#incorrect
    

