n=(input("Enter the Binary"))
l=len(n)
sum=0
for i in range(l):
    if n[l-i-1]=='1':
        sum=sum+(2**i)
        
print("Decimal is")
print(sum)