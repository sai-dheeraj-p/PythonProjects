
a1="-"*70
#DICTIONARIES
#creating dictionaries
#using {}
dict1 = {1:'hello', 2:'drj'}
dict2 = {"name": "drj", "age": 20, "city": "Hyd"}
#using dict()
dict3 = dict(name="dheeraj", age=20, city="hyderabad")
#creating an empty dictionary
empty_dict = {}
print("dict1 : ",dict1)
print("dict2 : ",dict2)
print("dict3 : ",dict3)
print("empty_dict : ",empty_dict)
print("Type of dict2 : ",type(dict2))
print("Length of dict2 : ",len(dict2))
print(a1)
#accessing dictionary elements
band = {
    "vocals": "Plant",
    "guitar": "Page"
}
print("band : ",band)
print("Vocals : ",band["vocals"])
print("Guitar : ",band.get("guitar"))
#accessing a key that doesn't exist
print("Drums : ",band.get("drums"))
print(a1)
#accessing dictionary keys, values and items
print("Dictionary keys : ",band.keys())
print("Dictionary values : ",band.values())
print("Dictionary items : ",band.items())
print(a1)
#checking if a key exists
print("Is guitar in band? : ","guitar" in band)
print("Is triangle in band? : ","triangle" in band)
print("Is triangle NOT in band? : ","triangle" not in band)
print(a1)
#adding elements
band["bass"] = "JPJ"
print("band after adding bass : ",band)
#updating elements
band["vocals"] = "Coverdale"
print("band after changing vocals : ",band)
#another way to add or update (update)
band.update({"drums": "Bonham", "piano": "Jones"})
print("band after update : ",band)
#adding elements only if the key doesn't exist
band.setdefault("keyboard", "Rick")
print("band after setdefault : ",band)
print(a1)
#removing elements
#using pop()
popped_value = band.pop("bass")
print("Popped value : ",popped_value)
print("band after pop : ",band)
#using popitem() (removes the last inserted item)
popped_item = band.popitem()
print("Popped item : ",popped_item)
print("band after popitem : ",band)
#using del
del band["drums"]
print("band after deleting drums : ",band)
#using clear()
band.clear()
print("band after clear : ",band)
print(a1)
#looping through dictionaries
band = {
    "vocals": "Plant",
    "guitar": "Page",
    "bass": "JPJ",
    "drums": "Bonham"
}
#looping through keys
for key in band:
    print("Key : ",key)
#looping through values
for value in band.values():
    print("Value : ",value)
#looping through keys and values
for key, value in band.items():
    print(key, "->", value)
print(a1)
#copying dictionaries
#copy() creates a shallow copy (nested objects are still shared)
band_copy = band.copy()
band_copy["drums"] = "Dave"
print("Original band : ",band)
print("Copied band : ",band_copy)
#another way to copy using dict()
band_copy2 = dict(band)
print("Another copied band : ",band_copy2)
#reference assignment (not a real copy)
#band_copy = band
#print("Reference copy : ",band_copy)
#band_copy["drums"] = "Dave"
#print("Original band : ",band)
#print("Reference copy : ",band_copy)
print(a1)
#nested dictionaries
member1 = {
    "name": "Plant",
    "instrument": "vocals"
}
member2 = {
    "name": "Page",
    "instrument": "guitar"
}
members = {
    "member1": member1,
    "member2": member2
}
print("Members : ",members)
print("First member : ",members["member1"])
print("First member name : ",members["member1"]["name"])
print(a1)
#dictionary comprehension
squares = {number: number**2 for number in range(1, 6)}
print("Dictionary of squares : ",squares)
print(a1)
#SETS
#creating sets
nums = {1, 2, 3, 4}
nums2 = set((1, 2, 3, 4))
#{} creates an empty dictionary, use set() to create an empty set
empty_set = set()
empty_dict = {}
print("nums : ",nums)
print("nums2 : ",nums2)
print("empty_set : ",empty_set)
print("empty_dict : ",empty_dict)
print("Type of nums : ",type(nums))
print("Length of nums : ",len(nums))
print(a1)
#sets do not allow duplicate elements
nums = {1, 2, 2, 3}
print("Set without duplicates : ",nums)
#True is treated as 1 and False is treated as 0 (duplicates are removed)
nums = {1, True, 2, False, 3, 4, 0}
print("Set with True and False : ",nums)
print(a1)
#sets are unordered, output order is not guaranteed
#checking if an element exists
print("Is 2 in nums? : ",2 in nums)
print("Is 10 in nums? : ",10 in nums)
print(a1)
#sets are unordered and do not support indexing
#nums[0]  #this produces an error
#adding elements
nums.add(8)
print("nums after add : ",nums)
#adding multiple elements using update()
more_nums = {5, 6, 7}
nums.update(more_nums)
print("nums after update : ",nums)
#update() also works with lists, tuples and dictionaries
nums.update([10, 11])
nums.update((12, 13))
nums.update({"a": 14, "b": 15})
print("nums after updating with different collections : ",nums)
print(a1)
#removing elements
#remove() raises KeyError if the element doesn't exist
#nums.remove(15)
#print("nums after remove : ",nums)
#discard() does not raise an error if the element doesn't exist
nums.discard(100)
print("nums after discard : ",nums)
#using pop()
#pop() removes an arbitrary element, not necessarily the first or last
popped_num = nums.pop()
print("Popped element : ",popped_num)
print("nums after pop : ",nums)
#using clear()
nums.clear()
print("nums after clear : ",nums)
print(a1)
#combining sets
one = {1, 2, 3}
two = {3, 4, 5}
#using union()
combined_set = one.union(two)
print("Union of sets : ",combined_set)
#using the | operator
combined_set = one | two
print("Union using | : ",combined_set)
print(a1)
#keeping only common elements
one = {1, 2, 3}
two = {2, 3, 4}
#using intersection()
common_set = one.intersection(two)
print("Intersection : ",common_set)
#using intersection_update() (modifies original set)
one.intersection_update(two)
print("one after intersection_update : ",one)
print(a1)
#keeping everything except common elements
one = {1, 2, 3}
two = {2, 3, 4}
#using symmetric_difference()
different_set = one.symmetric_difference(two)
print("Symmetric difference : ",different_set)
#using symmetric_difference_update() (modifies original set)
one.symmetric_difference_update(two)
print("one after symmetric_difference_update : ",one)
print(a1)
#finding elements that exist only in the first set
one = {1, 2, 3}
two = {2, 3, 4}
difference_set = one.difference(two)
print("Difference : ",difference_set)
#using difference_update() (modifies original set)
one.difference_update(two)
print("one after difference_update : ",one)
print(a1)
#checking relationships between sets
one = {1, 2}
two = {1, 2, 3, 4}
three = {5, 6}
print("Is one a subset of two? : ",one.issubset(two))
print("Is two a superset of one? : ",two.issuperset(one))
print("Are one and three disjoint? : ",one.isdisjoint(three))
print(a1)
#looping through sets
colors = {"red", "green", "blue"}
for color in colors:
    print("Color : ",color)
print(a1)
#set comprehension
squares_set = {number**2 for number in range(1, 6)}
print("Set of squares : ",squares_set)
print(a1)