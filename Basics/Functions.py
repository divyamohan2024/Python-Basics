"""Python Functions
   ----------------
A block of statements used to perform a specific action called a function.
The action in the method can be re-used so that duplication of logic would be removed.

Types of functions:
-------------------
There are 2 types of functions in python.
a. Built-in library functions - predefined functions eg:print(), min(), max(), input(),map() etc..
b. User defined functions - Functions declared, defined and invoked by user is called user define functions.
Syntax:
    def function_name(parameter): - <<def keyword is used to create a function>>
	    #Function Body

There are different types of used defined functions
1. parameterized functions - Functions that accept arguments/functions to process and return result is called parameterized functions.
def add(a,b):
"""
def add(a,b):
    print(a+b)

add(2,4) # we are invoking the function here

""" 2. Non parameterized function"""
def sub():
    a = 10
    b = 6
    print(a-b)

sub() #invoking the function here

""" Return type - It is used to store the result of any particular function somewhere in the program 
 "return" keyword is used to return a specific result   """
"""
def addition(a,b): #parameterized function
    return(a+b)

result = addition(2,4) # result variable will store the return value
print("value of result is ", result)

def subtraction(): #Non- parameterized function
    a = 10
    b = 6
    return(a-b)

new_result = subtraction()
"""
#---------------
"""
a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))

def multi():
    return(a*b)

c= multi()
print("value of c is ", c)
"""
#---------------- perform +-*/ operations

def calculator(a,b):
    return a + b, a - b, a * b, a / b

result1, result2, result3, result4 = calculator(5,3)
print("results are ", result1, result2, result3, result4)





