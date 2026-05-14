from OOPsConcepts.HierarchicalInheritance.Parent import Vehicle

class Bike(Vehicle):
    def vehicleDetails(self):
        super().VehicleDetails()
        super().VehicleFeatures()
        print("Bike is a 2 wheeler")

bike1 = Bike()
bike1.vehicleDetails()

