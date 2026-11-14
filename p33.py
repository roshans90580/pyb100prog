dig = int(input("enter a digit: "))
count = 0
if dig<=9:
    count+=1
elif dig<=99:
    count+=2
elif dig<=999:
    count+=3
elif dig<=9999:
    count+=4
elif dig<=99999:
    count+=5
else:
    print("sorry the progam can take 5 digits only! try again! ")
print(count)