import os  

# 1. getcwd()
# Concept: yeh current working directory ka path return karta hai
print("Current Directory:", os.getcwd())  


# 2. listdir(path)
# Concept: given path ki andar ki files aur folders ki list deta hai
print("Files in current directory:", os.listdir("."))  


# 3. mkdir(path)
# Concept: ek naya folder create karta hai
# os.mkdir("new_folder")   # uncomment karke test karna


# 4. rmdir(path)
# Concept: ek empty folder delete karta hai
# os.rmdir("new_folder")   # uncomment karke test karna


# 5. remove(file)
# Concept: ek file delete karta hai
# os.remove("test.txt")   # agar file exist karti ho


# 6. rename(src, dst)
# Concept: file ya folder ka naam change karne ke liye
# os.rename("old.txt", "new.txt")


# 7. path.exists(path)
# Concept: check karta hai ke file/folder exist karta hai ya nahi
print("Does 'main.py' exist?:", os.path.exists("main.py"))  


# 8. path.join()
# Concept: do paths ko safely join karta hai (cross-platform support)
print("Joined Path:", os.path.join("folder", "file.txt"))  
