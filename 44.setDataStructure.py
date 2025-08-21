# Basic Concept of Sets in Python
# Set banane ka tareeqa (unordered collection of unique elements)
mySet = {1, 2, 3, 4, 5}

# Features of Set:
# 1. Unordered → Elements ka order fix nahi hota
# 2. Unindexed → Index number se access nahi kar sakte
# 3. No duplicates → Ek hi element sirf ek baar store hota hai
# 4. Mutable → Banane ke baad elements add/remove kar sakte ho
# 5. Can store multiple data types → int, string, tuple etc. lekin list/dict nahi (kyun ke unhashable hote hain)
# 6. Fast membership test → "in" operator se fast checking hoti hai

# --- Create a set ---
print(mySet)

# --- Add element ---
mySet.add(6)  # Set me naya element add karna
print(mySet)

# --- Remove element ---
mySet.remove(3)  # Element remove karna (agar exist nahi karta to error aayega)
print(mySet)

# --- Discard element ---
mySet.discard(10)  #  Agar element nahi hai to error nahi aata
print(mySet)

# --- Loop through set ---
for item in mySet:
    print(item)  #  Har element print karega (order random hoga)

# --- Check membership ---
print(2 in mySet)   # True  2 set me hai ya nahi check karna)
print(10 in mySet)  # False

# --- Set operations ---
setA = {1, 2, 3}
setB = {3, 4, 5}

print(setA.union(setB))         # Union → dono sets ke elements (unique)
print(setA.intersection(setB))  # Intersection → common elements
print(setA.difference(setB))    # Difference → sirf setA ke unique elements
