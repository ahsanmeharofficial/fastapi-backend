import random  
import string  
import time  

def generate_unique_id():
    # Concept: timestamp (current time) + random letters + random digits = unique ID
    part1 = str(int(time.time()))              # current time in seconds
    part2 = ''.join(random.choices(string.ascii_uppercase, k=3))  # random 3 letters
    part3 = ''.join(random.choices(string.digits, k=3))           # random 3 digits
    return part1 + part2 + part3

# Example use
print("Unique ID:", generate_unique_id())
