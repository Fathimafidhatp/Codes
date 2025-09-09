#matrix
r=int(input("enter row"))
c=int(input("enter the colo"))
mat=[]
for i in range(r):
    li=[]
    for j in range(c):
        n=int(input("enter "))
        li.append(n)
    mat.append(li)
print("the matrix is")
for row in mat:
    print(row)

#transpose of that matrix

print("the trnspose of the matrix is")
trans_mat=[]
for i in range(r):
    roww=[]
    for j in range(c):
        roww.append(mat[j][i])
    trans_mat.append(roww)
for m in trans_mat:
    print(m)