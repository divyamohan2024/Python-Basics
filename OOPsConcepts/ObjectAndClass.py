# There are 2 types of variables in Python 1. instance variable 2.

class Student: # Student is the class
    schoolName="xyz school" # Global variable/Class Variable -> it is a common variable
    def __init__(self, name, age ): # name and age are attributes
        self.name = name  # self.name -> instance variable
        self.age = age  # self.age -> instance variable

# self is a keyword used to refer current object in the class ;
# Constructor - used to initialize an object
# __init__ -> is a keyword used to create a constructor
# self.name and self.age are variables(acts as a placeholder) -> these variables are known as instance variable(also known as object variable)
# instance variables are the variables that are passed to a constructor
# each instance is tied up with each individual objects that means it will vary for each objects eg: age and name changes based on the student
# static or common attributes can be defined as class variable or Global variable and the attributes which are tied up with objects can be defined as instance variable/obj variables

    print("This is a constructor")
    def display(self):
        print("Name: ", self.name)
        print("Age: ", self.age)
        print("School Name: ", Student.schoolName) # Syntax for invoking Global/Class Variable: ClassName.variable

student1 = Student("divya", "39")  # student1 is the object
student1.display()

student2 = Student("Elvina", "24") # student 2 is also an object
student2.display()

student3 = Student("Jesma", "25") # student 3 is also an object
student3.display()



"""----------------------------------------------------------------------------------------"""

class Car:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year

    def display(self):
        print("Make: ", self.make)
        print("Model: ", self.model)
        print("Year: ", self.year)

car1 = Car("Ford", "Explorer", "2015")
car1.display()

car2 = Car("Honda", "city", "2020")
car2.display()

car3 = Car("VW", "Tiguan", "2022")
car3.display()