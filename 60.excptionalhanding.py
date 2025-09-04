
# Exception Handling in Python
# Concept: Jab program run time par error de sakta hai
# to hum try-except use karke usko handle karte hain.

# 1. Single except block
try:
    x = 10 / 0
except ZeroDivisionError:
    print("Error: 0 se divide nahi ho sakta")

# 2. Multiple except blocks
try:
    num = int("abc")
except ValueError:
    print("Error: Value integer me convert nahi ho sakti")
except TypeError:
    print("Error: Type galat hai")

# 3. Single except for multiple errors
try:
    nums = [1,2,3]
    print(nums[5])
except (IndexError, KeyError):
    print("Error: Galat index ya key use ki gayi hai")

# 4. Default except (general case)
try:
    print(10 + "abc")
except:
    print("Kuch galat hua (General Error)")

# 5. else block (agar error na aaye)
try:
    print("Hello World")
except:
    print("Error aaya")
else:
    print("Error nahi aaya, else run hoga")

# 6. finally block (hamesha run hota hai)
try:
    file = open("test.txt")
except FileNotFoundError:
    print("File nahi mili")
finally:
    print("Ye block hamesha run hoga (cleanup)")

# 7. Raise exception manually
try:
    age = -5
    if age < 0:
        raise ValueError("Age negative nahi ho sakti")
except ValueError as e:
    print("Error:", e)
