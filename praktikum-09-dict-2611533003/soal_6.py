schedule = {
    "Monday": ["Algorithms", "Calculus"],
    "Tuesday": ["English"],
    "Wednesday": ["Algorithms", "Physics", "Discrete Math"],
    "Thursday": ["Physics", "Calculus"],
    "Friday": ["Discrete Math"],
}

# 6a: hari dengan mata kuliah terbanyak
busiest_day = ""
max_count = -1

for day in schedule:
    if len(schedule[day]) > max_count:
        busiest_day = day
        max_count = len(schedule[day])

print(f"Busiest day: {busiest_day} ({max_count} courses)")

# 6b: jumlah hari kemunculan sebuah mata kuliah
course = input("Course: ")
count = 0

for day in schedule:
    if course in schedule[day]:
        count += 1

print(f"{course}: {count} days")