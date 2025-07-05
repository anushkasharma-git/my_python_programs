
#Python program to print a list 
# without using the sort() function
# without an extra variable

l1=[124,865,908,54,2] 
print("Original List:", l1)

# sorting list using nested loops
for i in range(0, len(l1)):
	for j in range(i+1, len(l1)):
		if l1[i] >= l1[j]:
			l1[i], l1[j] = l1[j],l1[i]

# sorted list
print("Sorted List", l1)
