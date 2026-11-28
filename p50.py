spec = input("enter a number: ")
int_sum = 0
for digit in spec:
    digit = int(digit)
    fact = 1
    for i in range(1,digit+1):
        fact = fact*i
    int_sum = int_sum + fact
if int_sum == int(spec):
    print("strong")
else:
    print("not strong")
