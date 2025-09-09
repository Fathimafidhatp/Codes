import math

row = int(input("enter no: of rows"))
for i in range(row):
    for j in range(1,row-i+1):
        print(end=" ")
    for s in range(i+1):
        f = math.factorial(i)//(math.factorial(i-s)*math.factorial(s))
        print(f,end=" ")
    print()
