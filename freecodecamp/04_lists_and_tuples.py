a1="-"*70
#lists with different values
users = ['Drj', 'Link', 'Kirby']
data = ['Dave', 42, True]
empty_list = []
print("list-users : ",users)
print("list-data : ",data)
print("empty list:",empty_list)
print(a1)
#checking list elements
print("Drj in users : ", "Drj" in users)
print("Drj in empty_list : ", "Drj" in empty_list)
print(a1)
#accessing list elements
print("First element : ",users[0])
print("Second last element : ",users[-2])
print(a1)
#finding the index of an element
print("Index of Drj : ",users.index('Drj'))
print(a1)
#accessing elements inside a range
print("Elements from index 0 to 2 : ",users[0:2]) #2 is exclusive
print("Elements from index 1 : ",users[1:])
print("Elements from index -3 to -1 : ",users[-3:-1])
print(a1)
#len of a list
print("Length of data : ",len(data))
print(a1)
#adding elements
users.append('Mario')
print("After append : ",users)
#another way to add
users += ['Luigi']
print("After += : ",users)
#another way (extend)
users.extend(['wiz', 'issac'])
print("After extend : ",users)
print(a1)
color=["red","green","blue"]
fruit=["apple", "banana", "cherry"]
print("color : ",color)
print("fruit : ",fruit)
#adding one list to another
color.extend(fruit)
print("color after extending with fruit : ",color)
print(a1)
#adding an element to the starting of the list
color.insert(0, 'white')
print("color after inserting white : ",color)
#adding 2 elements at the 2nd position [2:2]
color[2:2] = ['black', 'grey']
print("color after inserting black and grey : ",color)
#slicing elements
#replacing elements with new ones
color[0:3] = ['gold', 'black', 'cyan','white']
print("color after replacing elements : ",color)
print(a1)
#removing elements
color.remove('cyan')
print("color after removing cyan : ",color)
#remove the last element
print("Removed last element : ",color.pop())
print("color after pop : ",color)
#deleting an item using del
del color[0]
print("color after deleting first element : ",color)
# delete data :
# del data
# print(data)
#clearing data
data.clear()
print("data after clear : ",data)
print(a1)
#list sorting (through capital and alphabetical order)
color[1:2] = ['Orange']
color.sort()
print("color after sort : ",color)
#sorting through alphabetical order only
color.sort(key=str.lower)
print("color after case-insensitive sort : ",color)
print(a1)
nums = [4, 42, 78, 1, 5]
#Reverse the existing order
nums.reverse()
print("Reversed nums : ",nums)
#Sort in ascending order (modifies original list)
nums.sort()
print("Ascending nums : ",nums)
#Sort in descending order (modifies original list)
nums.sort(reverse=True)
print("Descending nums : ",nums)
#sorted() returns a new list without modifying the original
print("New ascending list : ",sorted(nums))
print("New descending list : ",sorted(nums, reverse=True))
#Original list remains unchanged by sorted()
nums=[4, 42, 78, 1, 5]
print("Original nums : ",nums)
print(a1)
#copying a list
nums_copy = nums.copy()
my_nums = list(nums)
my_copy = nums[:]
print("nums_copy : ",nums_copy)
print("my_nums : ",my_nums)
#sorting copied list
my_copy.sort()
print("Sorted copied list : ",my_copy)
print("Original nums : ",nums)
print("Type of nums : ",type(nums))
print(a1)
mylist = [1, "wong", True]
print("mylist : ",mylist)
print(a1)
#tuples
a1="-"*70
#tuples
#creating tuples
user_info = tuple(('Drj', 42, True))
numbers = (1, 4, 2, 8, 2, 2)
single_item = ('Link',)
empty_tuple = ()
print("user_info : ",user_info)
print("numbers : ",numbers)
print("single_item : ",single_item)
print("empty_tuple : ",empty_tuple)
print("Type of user_info : ",type(user_info))
print("Type of numbers : ",type(numbers))
print(a1)
#accessing tuple elements
print("First element : ",user_info[0])
print("Last element : ",user_info[-1])
print("Elements from index 0 to 2 : ",user_info[0:2])
print(a1)
#checking tuple elements
print("Is Drj in user_info? : ",'Drj' in user_info)
print("Is 43 in user_info? : ",43 in user_info)
print(a1)
#finding the index of an element
print("Index of 8 : ",numbers.index(8))
print(a1)
#counting occurrences of an element
print("Number of times 2 appears : ",numbers.count(2))
print(a1)
#finding the length of a tuple
print("Length of numbers : ",len(numbers))
print(a1)
#concatenating tuples
more_numbers = (10, 20, 30)
combined_tuple = numbers + more_numbers
print("Original numbers : ",numbers)
print("More numbers : ",more_numbers)
print("Combined tuple : ",combined_tuple)
print(a1)
#repeating tuples
repeated_tuple = more_numbers * 2
print("Repeated tuple : ",repeated_tuple)
print(a1)
#unpacking tuples
(first, *middle, last) = numbers
print("First element : ",first)
print("Middle elements : ",middle)
print("Last element : ",last)
print(a1)
#converting a tuple into a list
new_list = list(user_info)
print("Converted list : ",new_list)
#modifying a tuple through list conversion
new_list.append('Kirby')
updated_tuple = tuple(new_list)
print("Updated tuple : ",updated_tuple)
print("Original tuple : ",user_info)
print(a1)
#nested tuples
nested_tuple = (('Drj', 42), ('Kirby', 25), ('Link', 30))
print("Nested tuple : ",nested_tuple)
print("First nested tuple : ",nested_tuple[0])
print("First element of first nested tuple : ",nested_tuple[0][0])
print(a1)
#looping through a tuple
for item in numbers:
    print("Tuple element : ",item)
print(a1)
#deleting a tuple
# del numbers
# print(numbers)