dig = input("enter a digit: ")
even = 0
odd = 0
for i in dig:
    if int(i)%2==0:
        even+=1
    else:
        odd+=1
print(even)
print(odd)