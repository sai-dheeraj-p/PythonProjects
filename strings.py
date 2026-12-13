a1='-'*90
#f-string
name = 'drj'
print(f"My name is {name}.")
#Arithmetic operations using F-strings
a = 5
b = 10
print(f"example number : {2 * (a + b)}.")
#Lambda Expressions using F-strings
print(f"example number : {(lambda x: x*2)(13)}")
#Float precision in the f-String Method
num = 3.14159
print(f"The value of pi is: {num:.5f}")
print(a1)
#string operations
#sub-strings
s1="terrarium"
s2="terra"
print(s2 in s1)
s1="terrarium_and_terrarian"
s2="terra"
print(s1.index(s2))
print(s1.rindex(s2))
print(s1.index(s2,10,23))
print(a1)
#concatenation
b1="terrarian "
b2="saves "
b3="terraria"
print("concatenation operator : ")
print(b1 + b2 + b3)
print(a1)
z1="Terrarium"
print(z1)
print("len function : ",len(z1))
y1=z1.upper()
print("upper method : ",y1)
x1=z1.lower()
print("lower method : ",x1)
print("isupper method : ",y1.isupper())
print("islower method : ",x1.islower())
print(a1)
#starts_with ends_with
s="terrarian_saves_terraria"
print("startswith method : ",s.startswith("terra"))
print("endswith method : ",s.endswith("terraria"))
print("startswith method from index 1 : ",s.startswith("terra",1))
print("endswith method from index 8 to end : ",s.endswith("terraria",8,len(s)))
print(a1)
s="character saves terraria"
print("s :",s)
print("split method : ",s.split())
s="character.saves.terraria"
print("s :",s)
print("split method with separator: ",s.split("."))
s=['character','saves','terraria']
print("s :",s)
print("join method : "," ".join(s))
s=['character','saves','terraria']
print("s :",s)
print("join method with separator : ",".".join(s))
print(a1)
#strip functions
s="--terraria--"
print("s :",s)
print("strip method : ",s.strip("-"))
print("lstrip method : ",s.lstrip("-"))
print("rstrip method : ",s.rstrip("-"))
print(a1)
#find method
s = "hello world"
print("s :",s)
print("find method :",s.find("world"))
n=len(s)
print("find method 2 :",s.find("world",1,n))
print(a1)
#pattern searching
n=input("enter the text :")
m=input("enter the pattern :")
for i in range(len(n) - len(m) + 1):
    if n[i:i+len(m)]==m:
        print(i,end=" ")
print("")
# print(a1)
#patter searching using find()
n=input("enter the text :")
m=input("enter the pattern :")
txt=n.find(m)
while txt>=0:
    print(txt,end=" ")
    txt=n.find(m,txt+1)
print("")
print(a1)
#reverse string
n=input("enter a string :")
print(n[::-1],end="")
print("")
#reverse string using loop
n=input("enter a string :")
m=""
for i in range(len(n)-1,-1,-1):
    m=m+n[i]
    print(m,end="")
print("")
print(a1)
#another method for reverse string
n=input("enter a string :")
rev=""
for i in n:
    rev=i+rev
print(rev)
print(a1)
#palindrome check
n=input("enter a string to check for palindrome :").lower()
m=n[::-1]
if n==m:
    print("the given string is a palindrome")
else:
    print("the given string is not a palindrome")
#decimal to binary
def dec_to_bin(n1):
    if n1==0:
        return 0
    rev1=""
    while n1>0:
        rev1=rev1+str(n1%2)
        n1=n1//2
    rev1=rev1[::-1]
    return rev1
n=int(input("enter a number :"))
print(dec_to_bin(n))
#bin to dec
def bin_to_dec(ne):
    rev2=bin(ne)[2:]
    rev2=rev2[::-1]
    return rev2
ne=int(input("enter a number :"))
print(bin_to_dec(ne))
#binary to decimal
def bin_to_dec(n):
    rev=n[::-1]
    dec=0
    for i, digit in enumerate(rev):
        x = int(digit)
        dec += x * (2 ** i)
    return dec
n=(input("enter the number :"))
print(bin_to_dec(n))