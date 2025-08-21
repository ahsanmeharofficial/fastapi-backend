# Method 1: Simple Import
# Concept: is method mai pura module import hota hai, aur function use karne ke liye module_name.function likhna parta hai
import math
print(math.sqrt(16))  


# Method 2: Import with Alias (as)
# Concept: is method mai module ko ek short name (alias) de dete hain taa ke likhne mai aasani ho jae
import math as m
print(m.sqrt(25))  


# Method 3: Import Specific Function/Class
# Concept: is method mai sirf specific functions/classes import hote hain, module ka naam bar bar likhne ki zarurat nahi hoti
from math import sqrt, pi
print(sqrt(36))  
print(pi)  


# Method 4: Import All Functions (*)
# Concept: is method mai module ke saare functions import ho jaate hain, lekin yeh best practice nahi hai kyunki name clash ho sakta hai
from math import *
print(sqrt(49))  
print(pi)  
