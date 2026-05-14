# Dictionary is a data structure that stores the value in key : value pairs
# - The value in a dictionary can be of any data type and can be duplicated
# - whereas keys cant be repeated and must be immutable
# eg: student = { id : 1001, name : "Haritha" }

d1 = {1:"apple", 2:"orange", 3:"apple"} # Key must be unique but values can repeat
print(d1)

print(d1.get(1))
print(d1.get(3)) # get is an inbuild  method used to get the element at the given key

print(d1[2])

# another way to create a dictionary
d2 = dict(a=1, b=2, c=3) # dict is a keyword used to create a dictionary
print(d2)

# update - update a value in the dictionary
d1[2] = "berry"
print(d1)

d2['c'] = "apple"
print(d2)

# Remove
d3 = dict(a=1, b=2, c=3)
del d3['b'] # del is a keyword used to remove the memory
print(d3)



