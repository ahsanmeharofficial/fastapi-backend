
# Abstraction in Python (OOP) Abstraction ka matlab hai sirf zaroori details show karna,
#             unnecessary details hide kar dena.
#             Iske liye "abstract class" aur "abstract methods" use hote hain.


from abc import ABC, abstractmethod   # ABC = Abstract Base Class

# Abstract Class
class Vehicle(ABC):   # Roman Urdu: Abstract class banayi (direct object nahi ban sakta)
    
    @abstractmethod
    def move(self):   # Roman Urdu: Abstract method (sirf define kiya, implement nahi)
        pass

# Child Class 1
class Car(Vehicle):  
    def move(self):
        print("Car drives on road")  # Roman Urdu: Car ka apna move kaam

# Child Class 2
class Boat(Vehicle): 
    def move(self):
        print("Boat sails on water")  # Roman Urdu: Boat ka apna move kaam

# Child Class 3
class Airplane(Vehicle):
    def move(self):
        print("Airplane flies in sky")  # Roman Urdu: Airplane ka apna move kaam

# ---------------------------------
# Abstraction ke fayde:
# 1. Parent class me sirf idea define kar dete hain (jaise move()).
# 2. Child classes us idea ko apne hisaab se implement karti hain.
# 3. User ko sirf "important functionality" dikhayi deti hai,
#    implementation details hide ho jaati hain.
# ---------------------------------

# Abstraction ka practical example:
vehicles = [Car(), Boat(), Airplane()]

for v in vehicles:
    v.move()  # Har class apna apna move method run karegi
