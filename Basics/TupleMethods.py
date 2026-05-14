tuple1 = (2,5,"asc",-3,23,98,"aaa",23.4)
print(tuple1[-1])

# Slicing
print(tuple1[2:5]) # prints 2 3 4
print(tuple1[:5]) # prints from start to 4
print(tuple1[2:]) # prints from 2 to the end

# Concatenation
tuple2 = (2,"a",-33)
concatTuple = tuple1 + tuple2
print(concatTuple)

# Reverse - there is no reverse function for tuple like it is in list so we use :: operator and use -1 => which inturn means reversing from last to first
print(tuple2[::-1])

# Sort - there is no sorting available in Tuple



