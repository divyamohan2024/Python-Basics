from OOPsConcepts.HierarchicalInheritance.Parent import Vehicle

class Car(Vehicle):

    def VehicleDetails(self):
        super().VehicleFeatures()
        super().VehicleDetails()
        print("car is a 4 wheeler")

car1 = Car()
car1.VehicleDetails()

