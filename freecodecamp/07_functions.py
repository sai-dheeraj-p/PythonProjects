
a1=('-'*99)

#basic function
def hello_world():
    print("Hello world!")

hello_world()
print(a1)

#positional arguments
def student(name, age, course):
    print("Name : ",name)
    print("Age : ",age)
    print("Course : ",course)

student("Alex", 20, "Python")
print(a1)

#keyword arguments
student(course="Python", name="Alex", age=20)
print(a1)

#default arguments
def add_numbers(num1=0, num2=0):
    if (type(num1) is not int or type(num2) is not int):
        return 0
    return num1 + num2

total = add_numbers(7, 2)
print("Total : ",total)

print("Default arguments : ",add_numbers())
print("One argument : ",add_numbers(7))
print("Two arguments : ",add_numbers(7, 2))
print(a1)

#variable-length arguments *args
def multiple_items(*args):
    print(args)
    print(type(args))

multiple_items("Dave", "John", "Sara")
print(a1)

#using *args to add multiple numbers
def add(*args):
    total = 0
    for num in args:
        total += num
    return total

print("Sum : ",add(10, 20))
print("Sum : ",add(10, 20, 30))
print("Sum : ",add(10, 20, 30, 40))
print(a1)

#variable-length keyword arguments **kwargs
def mult_named_items(**kwargs):
    print(kwargs)
    print(type(kwargs))

mult_named_items(first="Dave", last="Gray")
print(a1)

#using **kwargs to access key-value pairs
def employee(**kwargs):
    for key, value in kwargs.items():
        print(key, ":", value)

employee(name="Alex", age=25, salary=30000, department="IT")
print(a1)

#return vs print
def add_numbers(num1, num2):
    return num1 + num2

result = add_numbers(10, 20)
print("Returned result : ",result)
print(a1)

#pass
def future_function():
    pass

print("pass allows an empty function.")
print(a1)

#calling a function inside another function
def multiply(num1, num2):
    return num1 * num2

def calculate():
    result = multiply(5, 4)
    print("Result : ",result)

calculate()
print(a1)

#local scope
def my_function():
    x = 10
    print("Local x : ",x)

my_function()
#print(x) #this causes an error because x is local to my_function()
print(a1)

#global scope
x = 100

def show_global():
    print("Global x : ",x)

show_global()
print(a1)

#global keyword
count = 0

def increase_count():
    global count
    count += 1

increase_count()
print("Count : ",count)
print(a1)

#unpacking arguments using *
def add_numbers(num1, num2, num3):
    return num1 + num2 + num3

numbers = [10, 20, 30]
print("Unpacked arguments : ",add_numbers(*numbers))
print(a1)

#unpacking keyword arguments using **
def student(name, age, course):
    print("Name : ",name)
    print("Age : ",age)
    print("Course : ",course)

details = {"name":"Alex", "age":20, "course":"Python"}
student(**details)
print(a1)

#docstrings
def greet():
    """This function displays a greeting."""
    print("Hello!")

greet()
print("Docstring : ",greet.__doc__)
print(a1)

#lambda function
square = lambda x: x**2
print("Square : ",square(5))
