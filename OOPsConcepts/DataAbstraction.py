# Data Abstraction - It is a process of hiding the implementation details and showing only the required data to the users
# "ABC" -> inbuild class -> It is a default class provided by Python to achieve Data Abstraction
# The class which is inheriting the ABC class will turn into an Abstract Class
# If ABC is the parent class and child class will be the Abstract class
# An Abstract class contains both "Abstract method" and "Non-Abstract Method"
# Abstract method -> data hiding happens here -> There is no method body
# Non-Abstract Method or Concrete Method - it is just normal method

# An Abstract class must have at-least 1 Abstract Method
# We need to use the pass(loop control statement) until defining the logic
# Annotation -> If we should make a regular method into an ABstract Method we need to use Annotation ->"@abstractmethod"
# We cannot create an object for the Abstract Class
# If we need to invoke the methods of an Abstract class we should create another class which is extending the Abstract Class and create the object
#   for the child class
from abc import ABC, abstractmethod


class Animal(ABC): # Now it is an Abstract class coz it is inheriting from ABC class
    @abstractmethod
    def sound(self): # Abstract Method -> has no body
        pass

    def eat(self): # Non-Abstract Method
        print("Animal Eats")

class Cat(Animal): # child class -> we create object here
    def sound(self): # -> this method will override the Abstract Class's method Sound
        print("Cat makes sound")

cat1 = Cat()
cat1.sound()
cat1.eat()