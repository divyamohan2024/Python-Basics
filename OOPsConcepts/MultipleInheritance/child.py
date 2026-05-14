from OOPsConcepts.MultipleInheritance.Father import Father
from OOPsConcepts.MultipleInheritance.Mother import Mother

class Child(Mother,Father):
    def skills(self):
        super().skills() # if the skill() function is used on both Father or Mother class then one class overrides another class. the overriding is based on the parameter value given within child class eg:Child (Father, Mother) -> here father ll override mother
        super().display()
        print("Child plays")

child1 = Child()
child1.skills()

