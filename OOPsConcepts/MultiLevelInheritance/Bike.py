from Vehicle import Vehicle

class Bike(Vehicle): # parent class
    def __init__(self,brand,model,year):
        super().__init__(model,year)
        self.brand = brand

    def display(self):
        print(self.brand)
        super().display()

