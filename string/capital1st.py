#wap to capitalise first and last letter of a string
print("enter a word or a sentence")
str=input()
l=len(str)
if ord(str[0])>96 & ord(str[l-1])<123:
    starting=str[0].upper()
    ending=str[l-1].upper()
print(starting+str[1:l-1]+ending)    
print(l)

