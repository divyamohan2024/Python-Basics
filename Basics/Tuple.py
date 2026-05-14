# Tuple
# - It is an ordered immutable(value cannot be changed) collection of elements.
# - the elements are accessed by the integer indices starting from 0
# - Once a tuple is created its elements cannot be changed, added or removed
# Tuple is denoted by function brackets ()

tuple1 = ()
print(tuple1)

tuple2 = (305,"abc",-3,0,23)
print(tuple2)

# How to create a Tuple from a List
fruits = ["apple", "banana", "cherry"] # Create a list
print(fruits)
tuple3 = tuple(fruits) # here tuple() is an inbuild function used to create tuple from a list
print(tuple3)

# Repetitive Tuple - to print a tuple elements more than 1 time
repTuple = (5,) * 5 #, should be given as syntax only for numbers
print(repTuple)

repTuple2 =("pyhton ") * 5
print(repTuple2)

