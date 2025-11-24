# Task 1: Welcome message
print("Welcome to my Python program!")

# Task 2: Ask the user for input
hours = input("How many hours did you study today?")

# Task 3: Convert input and calculate weekly hours
hours = float(hours)
weekly_hours = hours * 7

# Task 4: Print the result
print(f"You are on track to study {weekly_hours} hours this week.")

# Task 5: Handle invalid number input
try:
    hours = float(hours)
except ValueError: 
    print("Please enter a valid number.")
    exit()
weekly_hours = hours * 7

# Task 6: Final Cleanup & Comments