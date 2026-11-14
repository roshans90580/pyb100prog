int = int(input("enter val of n : "))
count = 0
for i in range(1,int):
    if (i%3==0):
        count+=1
        print(f"{i} is div by {3}")
    elif(i%5==0):
        count+=1
        print(f"{i} is div by {5}")
