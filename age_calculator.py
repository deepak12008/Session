from datetime import date

while True:
    try:
        birth_year = int(input("Enter your birth year (YYYY):"))
        if birth_year < 1926 or birth_year > date.today().year:
            raise ValueError("Year must be between 1926 and the current year.")
        break
    except ValueError as e:
        print(f"Invalid input: {e}. Please try again.")

while True:
    try:
        birth_month = int(input("Enter your birth month (MM):"))
        if birth_month < 1 or birth_month > 12:
            raise ValueError("Month must be between 1 and 12.")
        break
    except ValueError as e:
        print(f"Invalid input: {e}. Please try again.")

while True:
    try:
        birth_day = int(input("Enter your birth day (DD):"))
        if birth_day < 1 or birth_day > 31:
            raise ValueError("Day must be between 1 and 31.")
        # Check for valid day in month
        if birth_month == 2 and birth_day > 29:
            raise ValueError("February cannot have more than 29 days.")
        elif birth_month in [4, 6, 9, 11] and birth_day > 30:
            raise ValueError(f"{birth_month} cannot have more than 30 days.")
        break
    except ValueError as e:
        print(f"Invalid input: {e}. Please try again.")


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
    
