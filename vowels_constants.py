a=input("enter a string")
V="aeiouAEIOU"
Vc=0
C=0
for i in range(len(a)):
    if a[i] in V:
        Vc=Vc+1
    elif a[i].isalpha():
        C=C+1
print(C,"no of constanonts")
print(Vc,"no of vowels")