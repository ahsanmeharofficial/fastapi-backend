# -------------------------------
# Polymorphism in Python (OOP)
# Polymorphism = Same method name, different behavior
# Roman Urdu: Ek hi method ka naam, lekin alag alag classes me alag kaam
# -------------------------------

class Cat:
    def sound(self):
        return "Meow Meow"  # Roman Urdu: Cat ka apna sound

class Dog:
    def sound(self):
        return "Woof Woof"  # Roman Urdu: Dog ka apna sound

# Loop me same method call ho raha hai lekin output alag aata hai
for animal in (Cat(), Dog()):
    print(animal.sound())

# -------------------------------
# Polymorphism with Inheritance (Method Overriding)
# Roman Urdu: Parent class ka method child class me same naam se likh kar uska behavior change karna
# -------------------------------

class Vehicle:
    def move(self):
        print("Vehicle can move")  # Parent ka general method

class Car(Vehicle):
    def move(self):  # Override (same method, different kaam)
        print("Car drives on road")

class Boat(Vehicle):
    def move(self):  # Override
        print("Boat sails on water")

# Same method "move()" ka call, lekin object ke hisaab se alag kaam hoga
v1 = Car()
v2 = Boat()

v1.move()   # Output: Car drives on road
v2.move()   # Output: Boat sails on water

# -------------------------------
# Roman Urdu Concept Recap:
# Polymorphism = "Poly" (many) + "Morph" (forms)
# Yani ek hi cheez ke multiple forms.
# Example: move() ya sound() ek naam hai, lekin har object usko apne tareeqe se define karta hai.
# -------------------------------
