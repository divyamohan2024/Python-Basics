# 1. Write a program to input a string and print its length

message = str(input("Enter a message: "))
length = len(message)
print("length of the entered message is ",length)

# 2. Read a message from user and Convert a string to:
# (a)Uppercase
# (b)Lowercase
# (c) Replace all spaces with underscores (_).
# (d) Find the first and last character of a string

string = str(input("Enter a string: "))
length = len(string)

print("String in Upper Case ",string.upper())
print("String in Upper Case ",string.upper())
print("Replaced all the spaces with underscore", string.replace(" ", "_"))
print("First character of the entered string is ", string[0])
print("Last Character of the entered string is ", string[-1])