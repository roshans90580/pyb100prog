a = int(input("enter num A : "))
b = int(input("enter num B : "))
while a!=b:
    if a > b :
        a = a-b
    else:
        b = b-a
print("GCD (HCF) is:", a)