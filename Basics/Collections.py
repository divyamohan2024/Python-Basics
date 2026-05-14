# Collection  - It is a group of objects or collection of objects.
# Collection is a library that is used to store group of objects
# We can store the data to a collection in multiple ways ( list, tuple, set, dictionary )

# List - It is an unordered collection of elements but if we want to access a value we need to use the indexes, index always starts from 0
# In python we can create a list in many way - []
list1 = ["apple", 123, 'a', 1.5]
print(list1)

# Repetitive list
repList = ["Good Morning"] * 10
print(repList)

# Access List elements using index
print(list1[2])
print(list1[-3])

# insert a new value into the list
list1.insert(2,"banana")
print(list1)

# append - add new item to the end of the list
list1.append("orange")
print(list1)

# index - used to identify the index of a given value/element
print(list1.index("orange"))
# print(list1.index("berry")) # returns nothing

# Sorting - used to sort the list into assending/decending order
list2 = [22,2,12,35,105,2,-18]
list2.sort()
print(list2) # by default, it will sort in assending order

# reverse
list2.reverse() # sorts in descending order
print(list2)

# Sort LIST in Descending order
List = [22,-3,4,25,33]
List.sort()
print(List)
List.reverse()
print(List)


# find the number of occurrence
print(list2.count(2))
print(list2.count(12222))




