a=input("enter a string ")
l=len(a)
d="" #empty loop cheth save aakunnadh
for i in range(l):
    s=a[l-i-1]# ivide +1 koduthal if i+0 vannal  out of range aavum range
    d=d+s
if a==d:
    print("palindromic")
else:
    print("not")

