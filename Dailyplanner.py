
print("====SMART SCHOOL DAY PLANNER====")
print("Answer 3 quick questions and i will plan your day!\n")

day   = input("What day is it? (Monday to Sunday):").strip().capitalize()
weather = input("Whats the weather like? (Sunny / Rainy / Cloudy / Snowy):").strip().lower()
homework = input("Is your Homework completed? (Yes / No):").strip().lower()

print()
print(f"===Your plan for {day}====")
print("-" * 35)

if day in ("Saturday", "Sunday"):
    print("Day type :weekend - enjoy your free time:)!")
elif day == "Monday":
    print("Day type : First day of the week - Pack your weekly planner and start a fresh day!")
elif day == "Friday":
    print("Day type : Last  school day. Return library books today at the library.")
elif day in ("Tuesday", "Wednesday", "Thursday"):
    print("Day type : Regular School day - Stay focused !")
else:
    print("Day type  : Day not recognized,please check the spelling and enter a valid day.")

if weather == "sunny" and homework == "yes":
    print("After school: Head to the park - great weather and homwwork is done:D!")

if weather == "rainy" or weather == "cloudy":
    print("Wether tip: Pack your umbrella - it may get wet outside.")

if not (homework == "yes"):
    print("Homework  : Complete your homework first before heading outside.")

if weather == "rainy" and not (homework == "yes"):
    print("Best plan: Stay in,finish your homework and watch your favourite cartoon or show.")

elif weather == "sunny" and homework == "yes" and not (day in ("Saturday", "Sunday")):
    print("Best plan: All set for a great school day - you are prepared!")
elif day in ("Saturday", "Sunday") and weather == "sunny":
    print("Best plan: Perfect weather for the weekend,enjoy playing outside and have fun!")
else:
    print("Best plan : Take it one step at a time - you got this!")