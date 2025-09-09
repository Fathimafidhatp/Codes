r=int(input("row"))
c=int(input("col"))
matrix=[]
for i in range(r):
    li=[]
    for j in range(c):
        if i<=j:
            li.append(1)
        else:
            li.append(0)
    matrix.append(li)
for row in matrix:
    print(row)