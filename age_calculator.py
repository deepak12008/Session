from datetime import date


birth_year = int(input("Enter your birth year (YYYY):"))
birth_month = int(input("Enter your birth month (MM):"))
birth_day = int(input("Enter your birth day (DD):"))

today = date.today()

age = today.year - birth_year 
month = today.month - birth_month
day = today.day - birth_day
if (today.month, today.day) < (birth_month, birth_day):
    age -= 1

if day < 0:
    month -= 1
    day += (date(today.year, today.month, 1) - date(today.year, today.month - 1, 1)).days


if month < 0:
  month += 12

print(f"You are {age} years, {month} months, and {day} days old.")
    
