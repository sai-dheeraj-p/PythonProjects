a1="-"*69
#LAMBDA AND HIGHER ORDER FUNCTIONS
from functools import reduce

#LAMBDA FUNCTIONS

def squared(num): return num * num
#lambda num : num * num

print("Squared : ",squared(2))

def add_two(num): return num + 2
#lambda num : num + 2

print("Add two : ",add_two(12))

def sum_total(a, b): return a + b
#lambda a, b : a + b

print("Sum total : ",sum_total(10, 8))

#Using lambda directly
print("Lambda squared : ",(lambda num: num * num)(2))
print("Lambda addition : ",(lambda a, b: a + b)(10, 8))

#LAMBDA WITH FUNCTIONS

def funcBuilder(x):
    return lambda num: num + x

add_ten = funcBuilder(10)
add_twenty = funcBuilder(20)

print("Add ten : ",add_ten(7))
print("Add twenty : ",add_twenty(7))

#HIGHER ORDER FUNCTIONS

#map() applies a function to every item
numbers = [3, 7, 12, 18, 20, 21]

squared_nums = map(lambda num: num * num, numbers)

print("Squared numbers : ",list(squared_nums))

#filter() keeps items that satisfy a condition
odd_nums = filter(lambda num: num % 2 != 0, numbers)

print("Odd numbers : ",list(odd_nums))

#reduce() combines items into a single result
numbers = [1, 2, 3, 4, 5, 1]

total = reduce(lambda acc, curr: acc + curr, numbers, 10)

print("Total using reduce : ",total)
print("Total using sum : ",sum(numbers, 10))

#Using reduce() to count characters
names = ['Dave Gray', 'Sara Ito', 'John Jacob Jingleheimerschmidt']

char_count = reduce(lambda acc, curr: acc + len(curr), names, 0)

print("Total characters : ",char_count)

#USING MAP WITH OTHER FUNCTIONS
numbers = [1, 2, 3, 4, 5]

doubled_nums = list(map(lambda num: num * 2, numbers))
print("Doubled numbers : ",doubled_nums)

#Using map() with a named function
def multiply_by_three(num):
    return num * 3

tripled_nums = list(map(multiply_by_three, numbers))
print("Tripled numbers : ",tripled_nums)

#COMBINING MAP AND FILTER
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

even_squares = list(map(lambda num: num * num, filter(lambda num: num % 2 == 0, numbers)))
print("Squares of even numbers : ",even_squares)

#LIST COMPREHENSION ALTERNATIVE
even_squares2 = [num * num for num in numbers if num % 2 == 0]
print("Even squares using comprehension : ",even_squares2)
