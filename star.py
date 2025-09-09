# star problem
n=int(input("enter no:of rows:"))
i=1
while i<=n:
    j=0
    while j<(20-i):
        print(" ",end="")
        j=j+1
    k=1
    while k<(2*i):
        print("*",end="")
        k+=1
    print()
    i=i+1