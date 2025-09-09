from tabnanny import check

#first define the fynction then call it
def hey():
    print("hi fidha")

hey()

def hey(name):
    print("hi fidha "+name)

hey("how are you")


def hey(value):
    print("ok done "+value)

value = "completed"
hey(value)

def hey(person ):
    print("i am " + person +"my qualifiication is plustwo,you are selected" )



hey("fidha ")

def hey (*values): #edak vech add cheyyan
    print("nichu and me "+ values[0] + "we met each other at "+ values[1])


hey("are close frnds ", 'primary class')


value = 54 #global varibale (can use anywhere)

def sample():
    value =  93 # local variable (can only use inside local or sample)
    print(value)

sample()
print(value)


value = 33

def sample():
    value = 39
    value = value+3
    print(value)

sample()
print(value)

#KEY WORD ARGUMENT
 
def sample(name,age=67):
    print(name,age)

sample("fidha")
#SUM
def sample(value1, value2):
    sum = value1 + value2
    return sum

result = sample(39,23)
print(result)
