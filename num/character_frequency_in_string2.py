string="cwm fjord i is loda lassun"
map={}
for char in string:
    if char in map:
        map[char]+=1
    else:
        map[char]=1
for i in map:
    print(i,end="")
    print(f"=={map[i]}")

    #anagram