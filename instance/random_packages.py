import json
import random

# Predefined data for generating packages
cities = ["Islamabad", "Lahore", "Karachi", "Murree", "Hunza", "Skardu", "Swat", "Gilgit", "Multan", "Peshawar"]
activities = ["Sightseeing", "Adventure", "Weekend Getaway", "Historical Tour", "Beach Trip", "Cultural Experience", "Food Tour", "Mountain Hike", "City Tour", "Relaxation Retreat"]
durations = ["1 Day", "2 Days", "3 Days", "4 Days", "5 Days", "6 Days", "7 Days"]

# Generate 100 packages
packages = []
for i in range(1, 101):
    city = random.choice(cities)
    activity = random.choice(activities)
    duration = random.choice(durations)
    price = round(random.randint(15000, 100000), 2)
    
    package = {
        "title": f"{city} {activity} Package {i}",
        "description": f"Enjoy a {duration.lower()} {activity.lower()} in {city} with exciting activities, sightseeing, and local experiences.",
        "price": price,
        "duration": duration
    }
    packages.append(package)

# Save to JSON
with open("fh_travel_packages_100.json", "w") as f:
    json.dump(packages, f, indent=4)

print("100 FH Travel packages JSON file created successfully!")
