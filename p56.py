a = int(input("enter num A : "))
b = int(input("enter num B : "))
x = a
y = b
while a!=b:
    if a > b :
        a = a-b
    else:
        b = b-a
lcm = (x*y)//a
print("lcm is : ", lcm)