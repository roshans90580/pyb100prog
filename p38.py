dig = input("enter a digit: ")
largest = 0
for i in dig:
    if int(i) > largest:
        largest = int(i)
print(largest)