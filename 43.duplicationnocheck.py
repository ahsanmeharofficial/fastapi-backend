# Tuple banate hain jisme kuch duplicate numbers hain
numbersTuple = (1, 2, 3, 4, 2, 5, 1, 6)

# Duplicates check karne ka logic
duplicates = []  # Duplicate values store karne ke liye list

for num in numbersTuple:
    # Agar number ek se zyada baar aata hai aur duplicates me pehle se nahi hai
    if numbersTuple.count(num) > 1 and num not in duplicates:
        duplicates.append(num)

# Result print karte hain
if duplicates:
    print("Duplicate numbers found:", duplicates)
else:
    print("No duplicates found")
