a= input("enter")
l= len(a)
for i in range(l+1):#suffix
    print(a[i:])
for j in range(l+1):#preffix
    print(a[:j])