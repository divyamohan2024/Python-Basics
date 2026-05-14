from OOPsConcepts.MultiLevelInheritance.Bike import Bike

class MotorBike(Bike): # child class
    def __init__(self,color,brand, model, year):
        super().__init__(brand,model,year)
        self.color = color

    def display(self):
        print(self.color)
        super().display()

motorbike1 = MotorBike('blue','Honda','motorbike',2020)
motorbike1.display()