# --- Concept of self in Python OOP ---

class Car:
    # __init__ constructor me self har object ka apna data hold karega
    def __init__(self, brand, model, color):
        self.brand = brand    # self har object ka unique brand rakhta hai
        self.model = model    # self har object ka unique model rakhta hai
        self.color = color    # self har object ka unique color rakhta hai

    # Method me bhi self zaroori hai taki object ka data access ho
    def showInfo(self):
        print("Brand:", self.brand)
        print("Model:", self.model)
        print("Color:", self.color)

    # Method jo car ka color change karega
    def updateColor(self, newColor):
        self.color = newColor   # self ka use karke object ka color update
        print("Updated Color:", self.color)


# --- Object Creation ---
car1 = Car("Toyota", "Corolla", "White")
car2 = Car("Honda", "Civic", "Black")

# --- self ka kaam ---
car1.showInfo()   # car1 ka data print hoga
car2.showInfo()   # car2 ka alag data print hoga

# --- Update karne ke liye bhi self use hota hai ---
car1.updateColor("Red")  # car1 ka color change hoga
car2.updateColor("Blue") # car2 ka alag color change hoga
