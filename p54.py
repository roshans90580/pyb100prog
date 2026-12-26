fac = int(input("enter n"))
count = 0
for i in range(1,fac+1):
    if fac%i==0:
        count+=1
print(count)