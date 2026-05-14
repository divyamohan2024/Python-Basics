# Single inheritance
from OOPsConcepts.Inheritance import Vehicle

class Car(Vehicle): # child class
    def __init__(self, color,milage,model,year):
        super().__init__(model,year) # super() is a keyword that is used to access something from the parent class
        self.color = color
        self.milage = milage

    def print(self): # print is the function name here
        print(self.color)
        print(self.milage)
        super().display()

car1 = Car("red",10,"Mercedes",2020)
car1.print()

car2 = Car("blue",1000,"bmw",2025)
car2.print()






