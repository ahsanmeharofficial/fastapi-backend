# ==============================
# Python Errors ka Concept
# ==============================

# 🔹 Errors do type ke hote hain:

# 1. Syntax Error → Jab code Python rules follow na kare
#    Example: bracket close na karna, galat indentation, etc.
#    Ye compile time par detect hota hai (program run hi nahi hota)

# 2. Exception → Jab code sahi likha ho lekin run-time par crash kare
#    Example: 0 se divide karna, galat index access karna, etc.

# ==============================
# Common Exceptions:
# ==============================
# ZeroDivisionError   → 0 se divide karna
# NameError           → Undefined variable use karna
# TypeError           → Galat data type ka operation
# ValueError          → Sahi type hai lekin value galat
# IndexError          → List ka galat index
# KeyError            → Dictionary me wrong key
# AttributeError      → Object ka method/attribute missing
# FileNotFoundError   → File exist na kare

# ==============================
# Short Examples:
# ==============================

# Syntax Error Example
# print("Hello World"   # → bracket close na ho (SyntaxError)

# Exception Example
#print(10 / 0)        # ZeroDivisionError
#int("abc")           # ValueError
#nums = [1,2,3]; print(nums[5])   # IndexError
#data = {"name": "Ali"}; print(data["age"])  # KeyError
#x = 10; x.append(5)  # AttributeError
#open("abc.txt")      # FileNotFoundError