def primefactors(n):
    div = 2
    li = []
    while n > 1:
        while n % div == 0:
            li.append(div)
            n = n // div
        div = div + 1
    return li

num=int(input("enter the number"))
primef=primefactors(num)
print(f"prime factors of {num} are:{primef}")

