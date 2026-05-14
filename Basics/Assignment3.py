# 1. Print even numbers from 1 to 30 using for loop

for i in range(0,30,2):
    if i !=0:
        print(i)

# 2. Read a number from user until user enters N for the prompt "Do you want to continue? Y/N"

x = 0
while x >= 0:
    x = int(input("Enter a number: "))
    cont = str(input("Do you want to continue? Y/N "))
    if cont == "Y" or cont == "y":
        continue
    elif cont == "N" or cont == "n":
        break


