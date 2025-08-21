import time  

# time() function
# Concept: yeh current time deta hai in seconds since 1 Jan 1970 (epoch time)
print(time.time())  


# sleep() function
# Concept: yeh program ko kuch seconds ke liye rukwata hai
print("Wait for 3 seconds...")
time.sleep(3)
print("Done waiting!")  


# ctime() function
# Concept: yeh human readable format mai current time deta hai
print(time.ctime())  


# localtime() function
# Concept: yeh current time ko structured form mai deta hai (year, month, day etc.)
print(time.localtime())  


# gmtime() function
# Concept: yeh UTC (Universal Time Coordinated) format mai time deta hai
print(time.gmtime())  


# strftime() function
# Concept: yeh time ko apne format mai string bana kar deta hai
print(time.strftime("%Y-%m-%d %H:%M:%S"))  
