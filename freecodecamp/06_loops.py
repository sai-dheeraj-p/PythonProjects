
a1=('-'*80)

value = 1
#while loop with break
# while value <= 10:
#     print(value)
#     if value == 5:
#         break
#     value += 1
print(a1)

#while loop with continue
#value = 0
# while value < 10:
#     value += 1
#     if value == 5:
#         continue
#     print(value)
print(a1)

#while loop with else
value = 1
while value <= 5:
    print(value)
    value += 1
else:
    print("Value is now equal to " + str(value))
print(a1)

#range
r = range(10,20)
print("range from 10 to 20 : ",list(r))

r = range(10,20,2)
print("range with step 2 : ",list(r))

r = range(20,10,-2)
print("range in reverse : ",list(r))
print(a1)

#for loop
names = ["Dave", "Sara", "John"]
for x in names:
    print(x)
print(a1)

#traversing through a string
for x in "Mississippi":
    print(x)
print(a1)

#for loop with break
for x in names:
    if x == "Sara":
        break
    print(x)
print(a1)

#for loop with continue
for x in names:
    if x == "Sara":
        continue
    print(x)
print(a1)

#for loop with range
for x in range(4):
    print(x)
print(a1)

for x in range(2, 4):
    print(x)
print(a1)

#range with a step of 5
for x in range(5, 101, 5):
    print(x)
else:
    print("Glad that's over!")
print(a1)

#traversing through a list using index
numbers = [1, 2, 3, 4, 5]
for i in range(len(numbers)):
    print("index : ",i," value : ",numbers[i])
print(a1)

#for loop with condition
for x in range(20):
    if x % 5 == 0:
        print(x)
print(a1)

#while loop
n = int(input("enter the number : "))
i = 0
while i < n:
    print("drj")
    i += 1
print(a1)

#tables using for loop
n = int(input("enter the number : "))
for i in range(1, 11):
    print(n * i)
print(a1)

#tables using while loop
n = int(input("enter the number : "))
i = 1
while i <= 10:
    print(n * i)
    i += 1
print(a1)

#tables with user-defined multiples using for loop
n = int(input("enter the number : "))
m = int(input("enter the number of multiples : "))
for i in range(1, m + 1):
    print(n * i)
print(a1)

#tables with user-defined multiples using while loop
n = int(input("enter the number : "))
m = int(input("enter the number of multiples : "))
i = 1
while i <= m:
    print(n * i)
    i += 1
print(a1)

#finding the first factor of a number using for loop
n = int(input("enter the number : "))
for i in range(2, n + 1):
    if n % i == 0:
        print(i)
        break
print(a1)

#finding the first factor of a number using while loop
n = int(input("enter the number : "))
i = 2
while i <= n:
    if n % i == 0:
        print(i)
        break
    i += 1
print(a1)

#for loop with else
for x in range(5):
    print(x)
else:
    print("Loop completed!")
print(a1)

#for loop with break and else
for x in range(5):
    if x == 3:
        break
    print(x)
else:
    print("Loop completed!")
print(a1)

#nested loops
actions = ["codes", "eats", "sleeps"]

for name in names:
    for action in actions:
        print(name + " " + action + ".")
print(a1)

#changing the order of nested loops
for action in actions:
    for name in names:
        print(name + " " + action + ".")
print(a1)

#tables using nested loops
for i in range(1, 11):
    print(i, end=": ")
    for n in range(1, 11):
        print(n * i, end=" ")
    print()
print(a1)

#traversing through a nested list
ll = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
for i in ll:
    for j in i:
        print(j, end=" ")
    print()

#while loop with truthy and falsy values
value = "y"
count = 0

while value:
    count += 1
    print("Count : ",count)

    if count == 5:
        break
    else:
        value = 0
        continue
