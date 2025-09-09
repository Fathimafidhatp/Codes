def add(x, y):
    return x + y
def ubtract(x, y):
    return x - y
def multiply(x, y):
    return x * y
def divide(x, y):
    return x / y
num1 = int(input("Enterfirstnumber:"))
num2 = int(input("Entersecondnumber:"))
print("Selectoperation.")
print("1.Add")
print("2.Subtract")
print("3.Multiply")
print("4.Divide")
choice = int(input("Enteryourchoice"))
if choice == 1:
    result = add(num1, num2)
    print(num1, "+", num2, "=", result)
elif choice == 2:
    result = subtract(num1, num2)
    print(num1, "-", num2, "=", result)
elif choice == 3:
    result = multiply(num1, num2)
    print(num1, "*", num2, "=", result)
elif choice == 4:
    result = divide(num1, num2)
    print(num1, "/", num2, "=", result)
else:
    ("Invalid choice")