import math
#String data type:
#1.literal assignment
first="mega"
last="drj"
print(first);print(last)
#type checking
print(type(first))
print(type(last))
print(type(first)==str)
print(isinstance(first,str))
#constructor function
pizza=str("pepperoni")
print(pizza)
print(type(pizza))
print(type(pizza)==str)
print(isinstance(pizza,str))
#Concatenation
fullname = first + " " + last
print(fullname)
fullname += "!"
print(fullname)
#Casting a number to a string
decade = str(1980)
print(type(decade))
print(decade)
statement = "I like rock music from the " + decade + "s."
print(statement)
# Multiple lines
multiline = '''
Hey, how are you? 
I was just checking in
All good?
'''
print(multiline)
#Escaping special characters
sentence = 'I\'m back at work!\tHey!\n\nWhere\'s this at\\located?'
print(sentence)
#string methods
print(first)
print(first.lower())
print(first.upper())
print(first)

print(multiline.title())
print(multiline.replace("good", "ok"))
print(multiline)

print(len(multiline))
multiline += "      "
multiline = "       " + multiline
print(len(multiline))

print(len(multiline.strip()))
print(len(multiline.lstrip()))
print(len(multiline.rstrip()))

a1=("-"*80)
print(a1)

#building a menu
title="menu".upper()
print(title.center(30,"="))
print("coffee".ljust(25,".")+"$2".rjust(5))
print("milkshake".ljust(25,".")+"$6".rjust(5))
print("cheesecake".ljust(25,".")+"$12".rjust(5))
print(a1)
# string index values
print(first[1])
print(first[-1])
print(first[1:-1])
print(first[1:])
print(a1)
# Some methods return boolean data
print(first.startswith("m"))
print(first.endswith("a"))
#Boolean data type
my_value = True
x = bool(False)
print(type(x))
print(isinstance(my_value, bool))
print(a1)
# Numeric data types
# integer type
price = 100
best_price = int(80)
print(type(price))
print(isinstance(best_price, int))
print(a1)
# float type
gpa = 3.28
y = float(1.14)
print(type(gpa))
print(a1)
# complex type
comp_value = 5+3j
print(type(comp_value))
print(comp_value.real)
print(comp_value.imag)
print(a1)
# Built-in functions for numbers
print(abs(gpa))
print(abs(gpa * -1))
print(round(gpa))
print(round(gpa, 1))
print(math.pi)
print(math.sqrt(64))
print(math.ceil(gpa))
print(math.floor(gpa))
print(a1)
# Casting a string to a number
zipcode = "10001"
zip_value = int(zipcode)
print(type(zip_value))