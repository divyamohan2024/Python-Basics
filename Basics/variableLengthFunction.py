# Variable Length Function is a function that can accept any number of arguments -> this is only in python and not in other programming languages

def find_max(*args): # args -> arguments ; * means any number of arguments
    return max(args) # max() -> inbuild function used to find the max of numbers ; min() -> smallest number

a = find_max(1,2,3,4)
print(a)

# anonymous function - function without a name
# it is created using the lambda keyword so it is also called a lambda function
# Syntax: lambda arguments: expression

add = lambda a,b: a+b
print(add(5,4))



