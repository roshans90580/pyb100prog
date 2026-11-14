dig = input("enter a digit: ")
smallest = 0
for i in dig:
    if int(i) > largest:
        largest = int(i)
print(largest)