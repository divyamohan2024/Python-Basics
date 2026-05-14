# Encapsulation is the process of wrapping up of data(variables) and code(functions) into a single unit
# Visibility Modes / "Access modifiers" -(in java it is public, protected, private) --> In Python we only have Public, Private and Protected
# _ and __ are used here to define the properties in Public, Private and Protected Modifiers

class Person:
    def __init__(self, name, age, password):
        self.name = name # This is public -> can be accessed in another package and class
        self._age = age # if there is "_" it is protected variable -> restricted access ; -> can be accessed in another package and class
        self.__password = password # if there is "__" it is private variable -> not accessible in another class ->
        # we need 2 methods to access a private property inside a class. It is called "getter" and "setter"
        # Setter method is used to update the attribute
        # getter method is used for retrieval

    def set_password(self, password):
        self.__password = password
    def get_password(self):
        return self.__password

person1 = Person("John", 22, "abc123")
print(person1.name)
print(person1._age) # This is enough to retrieve protected variable
person1.set_password("abc123") # private variable can only be accessed within the class using "getter" and "setter" functions
print(person1.get_password())





