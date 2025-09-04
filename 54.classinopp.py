# 1. CLASS & OBJECT
class Car:
    # __init__ constructor (yeh object ki properties define karta hai)
    def __init__(self, brand, model):
        self.brand = brand   # "self" ka matlab current object ka reference
        self.model = model

    # Method (function jo class ke andar ho)
    def carInfo(self):
        return f"Brand: {self.brand}, Model: {self.model}"

