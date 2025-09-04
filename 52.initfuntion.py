# --- Concept of __init__ and self in Python ---

# Class banate hain
class Student:
    # __init__ function ek constructor hai jo object banate waqt automatic call hota hai
    def __init__(self, name, rollNo):
        # self ka matlab hai ke ye current object ko refer karta hai
        # self.name → har object ke liye alag name property banata hai
        self.name = name
        self.rollNo = rollNo
    
    # Method banate hain jo object ki info show kare
    def showInfo(self):
        print("Student Name:", self.name)
        print("Roll Number:", self.rollNo)

# Object banate waqt __init__ automatically call hota hai
student1 = Student("Ali", 101)
student2 = Student("Ahmed", 102)

# Method call karte hain
student1.showInfo()
student2.showInfo()
 
 
 
 #for eample
# --- Car Class with __init__ and self ---

class Car:
    # Constructor (__init__) jo har car ka brand, model aur color set karega
    def __init__(self, brand, model, color):
        self.brand = brand    # Har car ka apna brand
        self.model = model    # Har car ka apna model
        self.color = color    # Har car ka apna color

    # Method jo car ki info show karega
    def showInfo(self):
        print("Car Brand:", self.brand)
        print("Car Model:", self.model)
        print("Car Color:", self.color)
        print("---------------------------")

# 3 Cars banate hain (objects)
car1 = Car("Toyota", "Corolla", "White")
car2 = Car("Honda", "Civic", "Black")
car3 = Car("Suzuki", "Mehran", "Silver")

# Cars ki info print karte hain
car1.showInfo()
car2.showInfo()
car3.showInfo()
