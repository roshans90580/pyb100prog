n = int(input("enter val of n : "))
total_sum = 0
for i in range(1,n+1):
    if i%2==0:
        total_sum+=i
print(f"the total of even no from 1 to {n} is {total_sum}") 