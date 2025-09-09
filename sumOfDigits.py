def sum(n):
    if n==0:
        return n
    else:
        return n%10 +sum(n//10)

n=int(input("enter the value"))
print("sum of digits ",sum(n))