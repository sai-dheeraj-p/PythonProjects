
a1=('-'*69)

#scope
#global scope
name = "drj"
count = 1

#accessing a global variable inside a function
def greeting(name):
    print("Name : ",name)

greeting(name)
print(a1)

#local scope
#color is a local variable because it is created inside the function
def greeting(name):
    color = "black"
    print("Color : ",color)
    print("Name : ",name)

greeting(name)
print(a1)

#passing different arguments to a function
def greeting(name):
    print("Name : ",name)

greeting("kirby")
print(a1)

#calling a function inside another function
def another():
    greeting("kirby")

another()
print(a1)

#enclosing scope
#accessing a variable from an outer function inside an inner function
def first():
    name = "link"

    def second(name):
        print("Name : ",name)
        color = "white"
        print("Color : ",color)

    second("larry")

first()
print(a1)

#global keyword
#modifying a global variable inside a function
def last():
    global count
    print("Count before change : ",count)
    count = 3
    print("Count after change : ",count)

last()
print(a1)

#nonlocal keyword
#modifying a variable from the enclosing function
def first():
    name = "link"
    color = "white"

    def second(name):
        print("Name : ",name)
        nonlocal color
        color = "black"
        print("Color : ",color)

    second("larry")
    print("Color after inner function : ",color)

first()
