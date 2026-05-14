#String Handling
# String - It is a sequence of character eg:apple. String is index based. Index always starts from 0.
# a p p l e
# 0 1 2 3 4 --> index of the word apple.
# There are 2 types of indexing
# 1. Positive/Forward indexing - always start from 0. goes from left to right
# 2. Negative/Backward indexing - always starts from -1. goes from right to left
message = "This is a sample"

print(message[0])
print(message[12])

print(message[-1])
print(message[-12])

# to calculate the length of a string
length = len(message)
print("length of message is ", length)

for i in range(length): # default start=0, step=1
    print(message[i])

# Slicing - to extract a particular portion from a given string
print(message[1:5]) # prints from 1 to 4
print(message[3:10]) # prints from 4 to 9
print(message[:5]) # if 1st index is not give it defaults to 0
print(message[0:]) # if length/last index is not given it runs through the entire string and prints it

# Concatenation - it is used to combine multiple strings, + operator is used for concatenation
greeting = "Good Morning " + message
print(greeting)

# Case Changing - it is used to change the text into Upper Case , Lower Case and Capitalize
print(message.upper())
print(message.lower())
print(message.capitalize())
print(message.title())

# Searching - if the word present in the string it will return True, otherwise it will return False
print("This" in message)
print("this" in message)

# Replacing
newMessage = message.replace("This", "That")
print(newMessage)