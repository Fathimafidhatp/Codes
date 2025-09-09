a = input("enter a value 1 ")
b = input("enter a value 2 ")
#  """"this type function will give what tyoe of code is it
# eg; a=input()
# b=20  therefore by printing using tpye function a=str and b is int
# """"
print(type(a))
print(type(b))

temp = a
a = b
b = temp

print("first number"+ str(a)+ "second number"+str(b))