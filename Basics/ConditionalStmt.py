# Conditional Statements
# They are used to make a decision in our program
# the piece of code is executed when the given condition is true

# if Statement - used to check a condition
# syntax : if <condition>:
#                   <statements>

num = 10
if num >= 0:
    print("the given number is positive", num)

# if else statement - it will execute 1 block if the condition is true, otherwise execute the else block

num = -5
if num >= 0:
    print("the given number is positive", num)
else:
    print("the given number is negative", num)

# if elif - used when checking multiple conditions
# syntax : if <condition>:
#               <Statements>
#           elif <condition>:
#               <Statements>
#           .....
#           else:
#               <Statements>

age = 21

if age<13:
    print("child")
elif age>=13 and age<=18:
    print("Teenager")
else:
    print("adult")
# -----------------------------------------

X=int(input("Enter the value of X "))
Y=int(input("Enter the value of Y "))
Z = input("what would you like to do?")

if Z=="addition":
    print(X+Y)
elif Z=="subtraction":
    print(X-Y)
elif Z=="multiplication":
    print(X*Y)
elif Z=="division":
    print(X/Y)
else:
    print("invalid")