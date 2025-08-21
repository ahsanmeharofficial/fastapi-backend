from datetime import datetime, date, time, timedelta  

# 1. datetime.now()
# Concept: yeh current date aur time deta hai
print("Current DateTime:", datetime.now())  


# 2. date.today()
# Concept: yeh sirf current date deta hai (year, month, day)
print("Today's Date:", date.today())  


# 3. datetime.combine()
# Concept: yeh date aur time ko combine karke ek datetime object banata hai
d = date(2025, 8, 20)
t = time(14, 30)
print("Combined DateTime:", datetime.combine(d, t))  


# 4. strftime()
# Concept: yeh datetime ko apne format mai string bana kar deta hai
print("Formatted DateTime:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))  


# 5. strptime()
# Concept: yeh string ko datetime object mai convert karta hai
dt = datetime.strptime("2025-08-20 12:45:00", "%Y-%m-%d %H:%M:%S")
print("String to DateTime:", dt)  


# 6. timedelta
# Concept: yeh do dates/datetimes ka difference calculate karta hai
today = date.today()
future = date(2025, 12, 31)
diff = future - today
print("Days left in 2025:", diff.days)  
