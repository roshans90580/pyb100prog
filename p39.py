dig = input("enter a digit: ")
smallest = 9
for i in dig:
    if int(i) < smallest:
        smallest = int(i)
print(smallest)