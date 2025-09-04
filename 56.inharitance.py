# Parent Class (Base Class)
class Car:
    def __init__(self, brand, model):
        # self ka matlab current object
        self.brand = brand
        self.model = model

    def showCarDetails(self):
        # parent class ka method
        print(f"Brand: {self.brand}, Model: {self.model}")


# Child Class (Derived Class) -> Inheriting from Car
class ElectricCar(Car):
    def __init__(self, brand, model, battery_capacity):
        # super() parent class ka constructor call karta hai
        super().__init__(brand, model)
        self.battery_capacity = battery_capacity

    def showCarDetails(self):
        # Method overriding (child class apna version bana sakti hai)
        print(f"Brand: {self.brand}, Model: {self.model}, Battery: {self.battery_capacity} kWh")


# Another Child Class
class PetrolCar(Car):
    def __init__(self, brand, model, fuel_capacity):
        super().__init__(brand, model)
        self.fuel_capacity = fuel_capacity

    def showCarDetails(self):
        print(f"Brand: {self.brand}, Model: {self.model}, Fuel Tank: {self.fuel_capacity} liters")


# Objects create karte hain
tesla = ElectricCar("Tesla", "Model S", 100)
toyota = PetrolCar("Toyota", "Corolla", 50)

# Methods call karte hain
tesla.showCarDetails()   # ElectricCar wali details
toyota.showCarDetails()  # PetrolCar wali details

