#1. Take user input numbers in a loop and stop when the user enters 0.
num= int(input("Enter a number: "))

while num != 0:
    print("value entered by user is", num)
    num = int(input("Enter a number1: "))
else:
    print("number entered by user is zero")


#2. Print all characters of a string except vowels.

data = (input("Enter a string "))
count = 0
length = len(data)
i=0

while i < length:
    if data[i]=="a" or data[i]=="e" or data[i]=="i" or data[i]=="o" or data[i]=="u":
        count=count+1
    else:
        print(data[i])
    i=i+1
print("Number of vowels in the string is ", count)

#3. Print numbers from 1 to 50: Skip multiples of 5 Stop if number becomes greater than 40
for i in range(1,40,1):
    if i<40:
        if i%5 == 0:
            continue
        print(i)
    else:
        print("completed")
