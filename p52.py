harshad = input("enter n")
int_sum = 0
for n in harshad:
    int_sum += int(n)
if int(harshad) % int_sum == 0:
    print("harshD no")
else:
    print("not a harshad")