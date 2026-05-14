# Set
# - it is a collection of elements similar to List but duplicate elements are not allowed and it is unordered
# - we use {} for set
# - a Set in python is used to store a collection of elements that is unordered mutable(Values can be changed) and that do not allow duplicate elements.
# - Hetrogeneous unique elements are permitted

set1 = {}
print(set1)

Set2 = {1,2,3}
print(Set2)

# How to link a list to a set
list1 = [11,12,13]
# update() - It is an inbuild function used to link a list to a set -> this function used instead of concatenation in set
Set2.update(list1)
print(Set2)

# add() - It is used to link a Tuple to a Set
Tuple11 = ('x','y','z')
Set2.add(Tuple11)
print(Set2)

# clear() - Delete all elements in a set but do not delete the Set itself
set3 = {1,2,3,4,5}
set3.clear()
print(set3)

# Sorting - we can only sort numeric values eg: the set should not have string
set4 = {11,1,111,-1}
print(sorted(set4)) # by default it gets sorted in ascending order
# to sort by decending order - cannot be done

# Sort LIST in Descending order -> this cannot be dont in set or tuple.
List = [22,-3,4,25,33]
List.sort()
print(List)
List.reverse()
print(List)
