from pluralize import pluralize

minutes = int(input("Number of minutes? "))

hours = minutes // 60
remaining_minutes = minutes % 60

hour_text = pluralize(hours, "hour", "hours")
remaining_minutes_text = pluralize(remaining_minutes, "minute", "minutes")

# - no hours?   → print only the minute text
if hours == 0:
    print(remaining_minutes_text)
# - no minutes? → print only the hour text
elif remaining_minutes == 0:
    print(hour_text)
# - both?       → join them with "and"
else:
    print(f"{hour_text} and {remaining_minutes_text}")


