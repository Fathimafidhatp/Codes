a = int(input("enter a value"))

if a<(0):
    print("a is negative number ")
else:
    print("a is postive number ")

#THIS IF SAMPLE MAKING INTO A FUNCTION

def isitpositiveornegative(num):
    if num<0:
        print("num is neggative")
    else:
        print("num is positive")
