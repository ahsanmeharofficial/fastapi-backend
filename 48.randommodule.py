import random  

# 1. random()
# Concept: yeh 0 aur 1 ke beech random float number deta hai
print("Random float (0-1):", random.random())  


# 2. randint(a, b)
# Concept: yeh a aur b ke darmiyan ek random integer deta hai (inclusive)
print("Random int (1-10):", random.randint(1, 10))  


# 3. randrange(start, stop, step)
# Concept: yeh ek random number deta hai given range aur step ke sath
print("Random number from range(0, 20, 2):", random.randrange(0, 20, 2))  


# 4. choice(sequence)
# Concept: yeh list ya tuple se ek random element select karta hai
names = ["Ali", "Ahmed", "Omar", "Ahsan"]
print("Random choice:", random.choice(names))  


# 5. choices(sequence, k=n)
# Concept: yeh multiple random elements return karta hai (with repetition)
print("Random choices (3 names):", random.choices(names, k=3))  


# 6. shuffle(sequence)
# Concept: yeh list ke elements ko random order mai shuffle kar deta hai
random.shuffle(names)
print("Shuffled list:", names)  


# 7. uniform(a, b)
# Concept: yeh a aur b ke darmiyan ek random float number deta hai
print("Random float (1-5):", random.uniform(1, 5))  
