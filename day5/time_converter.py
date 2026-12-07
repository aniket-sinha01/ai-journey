minutes = int(input("Number of minutes? "))

hours = minutes // 60
remaining_minutes = minutes % 60

# Part 1: decide the hour words, once
if hours == 1:
    hour_text = "1 hour"
else:
    hour_text = f"{hours} hours"

# Part 2: decide the minute words, once
if remaining_minutes == 1:
    remaining_minutes_text = "1 minute"
else:
    remaining_minutes_text = f"{remaining_minutes} minutes"

# Part 3: decide what to print
# - no hours?   → print only the minute text
if hours == 0 and remaining_minutes > 0:
    print(remaining_minutes_text)
# - no minutes? → print only the hour text
if hours > 0 and remaining_minutes == 0:
    print(hour_text)
# - both?       → join them with "and"
if hours > 0 and remaining_minutes > 0:
    print(f"{hour_text} and {remaining_minutes_text}")


