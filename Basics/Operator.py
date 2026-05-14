x = 10
y = 20

# Arithmetic Operators -> + - * /    //->(Floor division) %-> Modulus
print("----Arithmatic  Operator----")
print("value of x+y is ", x+y)
print("value of y-x is ",y-x)
print("value of x*y is ",x*y)
print("value of x/y is ",x/y)

# // Floor Division -> does division and remove the decimal value
print("value of 5//2 is ",5//2)
print("value of x//y is ",x//y)

# % --> Modulus Operator -> used to return the reminder
print("value of 5 % 2 is ",5 % 2)

# ** -> Exponential operator -> It is used to raise a number to the power of another number
print("value of 2**3 is, ", 2**3) # 2 power 3

# Relational Operators -- These operators are used to compare two values they always return a boolean result(true or false) eg: <,>,==,>=,<=, !=
# ----------------------
print("----Relational Operator----")
a=20
b=25

print("value of a<b", a<b)
print("value of a>b", a>b)
print("value of a<=b", a<=b)
print("value of a>=b", a>=b)
print("value of a>!b", a!=b)
print("value of a==a", a==a)

c=5
d=5
print("value of c==d", c==d)

# = -> Assignment Operator -> These operators are used to assign values to variables
# ----------------------
# Short hand operator / Compound assignment operator  eg: +=, -=, /=, *=, //=, %=

#a=a+1 # this can be written as a+=1 -> if same operand(a) is on both sides of the "=" then it can be written as a+=1

#a=a-1 # this can be written as a-=1
print("----Short Hand Operator----")
a = 5 # 5 value is assigned to "a" variable
a +=5
print("value of a is ", a)

b=10
b-=5
print("value of b is ", b)

c=15
c/=3
print("value of c is ", c)

d=15
d*=3
print("value of d is ", d)

e=20
e//=20
print("value of e is ", e)

f=30
f%=50
print("value of f is ", f)


# Logical Operators - "And" , "or"
print("----Logical Operator----")
print(x<y and y<x) # True
print(x<y or y<x) # False

# Membership Operator - These operators are used to check whether a value exists inside a sequence like list, tuple, string, set or dictionary
# there are 2 keywords in membership operator : "in" and "not in"

a = "divya"
print('r' in a) # true
print('x' in a) # false
print('x' not in a) # true
print('a' not in a) # false

# Identity Operator - It is used to compare the memory location not the value.
# there are 2 keywords in identify operator: "is" and "is not"
print("----Identity Operator----")
a = "divya"
b = "Divya"
print(a is b) # false
print(a is not b) # true

# Operator Precedence and Operator Assosiativity
# a+b-c*d
# BODMAS - sequence

# Operator Presedence - - It defines the order in which operations are evaluated in an operation
# eg: 5+3*2 => 5+6 => 11 --> Here multiplication has the highest precendece so it will get evaluated first










