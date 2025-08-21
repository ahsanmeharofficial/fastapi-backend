# --- Basic Concept of Tuples in Python ---

# Tuple banane ka basic tareeqa
studentTuple = ("Ali", 20, "BSCS")

# Tuple ke features:
# 1. Ordered → Tuple me elements ka order fixed hota hai
# 2. Immutable → Tuple banane ke baad uske elements change nahi kiye ja sakte
# 3. Allows duplicate values → Ek hi value multiple times store ho sakti hai
# 4. Can store multiple data types → String, int, float, etc. ek hi tuple me ho sakte hain
# 5. Faster than list → Tuples thodi fast hote hain lists se, kyun ke immutable hote hain

# --- Accessing elements ---
print(studentTuple[0])  # Index 0 par "Ali"
print(studentTuple[1])  # Index 1 par 20

# --- Length of tuple ---
print(len(studentTuple))  # Tuple ke total elements ka count

# --- Tuple with duplicate values ---
colors = ("red", "blue", "red")
print(colors)

# --- Tuple containing different data types ---
mixedTuple = ("Zain", 25, True, 5.6)
print(mixedTuple)

# --- Loop through tuple ---
for item in studentTuple:
    print(item)  # Har element print karega

# --- Tuple unpacking ---
(name, age, degree) = studentTuple
print("Name:", name)
print("Age:", age)
print("Degree:", degree)
