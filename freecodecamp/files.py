a1="-"*99
print(a1)
#FILE HANDLING
import os

#File modes
#r = Read
#a = Append
#w = Write
#x = Create

#READ - error if the file doesn't exist
f = open("name_1.txt")
# print(f.read())
# print(f.read(4))
# print(f.readline())
# print(f.readline())

for line in f:
    print(line)
f.close()

#Handling file errors
try:
    f = open("name_1.txt")
    print(f.read())
except:
    print("The file you want to read doesn't exist")
finally:
    f.close()

print(a1)
#APPEND - adds content to the end of a file; creates it if it doesn't exist
f = open("name_2.txt", "a")
f.write("nux\n")
f.close()

f = open("name_2.txt")
print(f.read())
f.close()

print(a1)
#WRITE - overwrites existing content
f = open("name_3.txt", "w")
f.write("I deleted all of the context")
f.close()

f = open("name_3.txt")
print(f.read())
f.close()

print(a1)
#CREATING FILES
#Creates a new file but raises an error if it already exists
if not os.path.exists("name_3.txt"):
    f = open("name_3.txt", "x")
    f.close()

print(a1)
#DELETING FILES
#Avoid an error if the file doesn't exist
#if os.path.exists("name_5.txt"):
#    os.remove("name_5.txt")
#else:
#    print("The file you wish to delete does not exist")

print(a1)
#WITH STATEMENT
#The file is automatically closed when the with block ends
with open("name_1.txt") as f:
    content = f.read()

with open("name_2.txt", "w") as f:
    f.write(content)
print(a1)