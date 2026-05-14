# It is used to execute a block of code repeatedly
# for - it used when you know how many times the block needs to be executed
# Syntax
# for <Value>> in range(start, stop, step):
#       <statements>
#       ...........
# default value of start - 0
# default value of step - 1
# eg: results will be 1,2,3....
"""
for i in range(1,7,1):
    print(i)

for i in range(5): # here 5 is the stop value, default value of start is 0 and default value of step = 1 will be used
    print(i)

# print even numbers
for i in range(2,10,2): #(Start, stop,step)
    print(i)

x = "divya"
for i in x:
    print(i)

"""

# while - while loop in python is used repeatedly to execute a block of code as long as the condition is true
# It is also known as entry control loop
# Count how many vowels are in data
data = (input("Enter the data "))
count = 0
# len() - inbuild function used to find the length
length = len(data)
i=0

while i < length:
    if data[i]=="a" or data[i]=="e" or data[i]=="i" or data[i]=="o" or data[i]=="u":
        count=count+1
    i=i+1
print(count)


# while else -> while else loop is a combination where the else block executes only if the loop finishes normally

data = (input("Enter the data "))
count = 0
# len() - inbuild function used to find the length
length = len(data)
i=0

while i < length: # try i > length later
    if data[i]=="a" or data[i]=="e" or data[i]=="i" or data[i]=="o" or data[i]=="u":
        count=count+1
    i=i+1
else:
    print("execution is completed")
print(count)





