# We can achieve polymorphism either using function with Default Values or Variable Length Functions
from Basics.Functions import add


class Greet:
    def greeting(self, name=None): # None is an inbuild keyword -> value for name gets sorted only when a value is assigned
        # this function(greeting) is also known as Default Function or Function with Default Values coz we have None as parameter in the function
        if name:
            print("hello ", name)
        else:
            print("hello")

    def add(self, *args): # *args -> variable length function
        total = 0
        for arg in args:
            total += arg
        return total

greet1 = Greet()
greet1.greeting()
greet1.greeting("Divya")

print(greet1.add(2,3,4,5))

