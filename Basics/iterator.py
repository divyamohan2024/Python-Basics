# iterator is used to traverse through a list - it is like another version of for loop
# we can use iterator on set, tuples and list but cannot be used in Dictionary because it does not store values in index based but it stores the values in key : value pairs
"""
list1 = [111,222,333,444,555,666]
iterator = iter(list1) # iter is a keyword used to initialize a iterator. Iteration is required only when there is more than 1 element in the list
print(next(iterator)) # next is an inbuilt method used to point the next element in the list
print(next(iterator))
print(next(iterator))
print(next(iterator))
print(next(iterator))
print(next(iterator))
# print(next(iterator)) - if not commented will give 'StopIteration' exception - it is a built-in exception that caused when the entire list elements is traversed
"""

# iterating a list using a loop
list2 = [12,-3,25,87,-23,1.55]
length = len(list2)
print("length of list2",length)
i = 1
iterator = iter(list2)

while i <= length:
    print(next(iterator))
    i=i+1






