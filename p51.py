last = input("enter a number : ")
square = str(int(last)**2)
if square.endswith(last):
    print("automorphic")
else:
    print("not automorphic")