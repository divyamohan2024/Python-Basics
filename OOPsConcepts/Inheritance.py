# Inheritance - It is the process of acquiring the properties of an existing class to a newly formed class
# There are 5 diff types of inheritance
# 1. Single Level inheritance - It contains only "1 parent class" and "1 child class"
# 2. Multi Level Inheritance - Eg: Grand Parent Class> Parent class->"called intermediate class"(child of GrandParent -> It acts as a parent and a child) > Child Class (it gets properties of Parents class and Grand parents class)
# 3. Multiple Inheritance - It contains "multiple parents class" and "single child class"
# 4. Hierarchical Inheritance - It is opposite to Multiple Inheritance -> Contains "Single Parent class" and "multiple child classes" -> Not commonly in use
# 5. Hybrid Inheritance - It is the combination of all type of inheritance (i.e) mixing up of more than 1 type of inheritance -> not use much like others

class Vehicle: # Parent class
    def __init__(self, model, year):
        self.model = model
        self.year = year

    def display(self):
        print(self.model)
        print(self.year)



