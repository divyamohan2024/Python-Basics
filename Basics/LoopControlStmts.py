# These statements are used to change how loop behaves during the execution. they help us to skip iterations, stop loops, or do nothing for temporarly
# there are 3 keywords used as the loop control statements in python
# 1. break - used to exit the loop
# 2. continue - it is opposite to break stmt, (i.e) It will skip the current iteration. It will move to the next iteration of the loop.
# 3. pass - dont do anything until a special condition is given, (i.e) It acts as a placeholder statement
"""
# break
for i in range(1,6):
    if i==3:
        break
    print(i)

name="alexander"
for i in name:
    if i=="x":
        break
    print(i)

name = input("Enter your name: ")
length = len(name)
i = 0

while i<length:
    if name[i]=="x":
        break
    print(name[i])
    i=i+1
"""
# Continue

name = input("Enter your name: ")
length = len(name)
i = 0

for i in name:
    if i=="x":
        continue
    print(i)
    #i=i+1
"""
# pass

for i in range(1,6):
    if i==2:
        pass
    print(i)
"""
# infinite Loop - It is a loop that keeps running forever because its stopping condition is never reached.



