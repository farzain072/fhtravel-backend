import json
import random
from datetime import date, timedelta

# Predefined data
first_names = ["Ali", "Sara", "Ahmed", "Fatima", "Hassan", "Ayesha", "Faraz", "Zara", "Bilal", "Maria"]
last_names = ["Khan", "Haider", "Qureshi", "Shah", "Malik", "Raza", "Saeed", "Nawaz", "Ahmed", "Iqbal"]
email_domains = ["gmail.com", "yahoo.com", "hotmail.com", "outlook.com"]
messages_pool = [
    "I need more information about your travel packages.",
    "Can you help me with booking?",
    "What are your best offers for this month?",
    "I want to know about discounts.",
    "How can I customize my package?",
    "Do you provide group discounts?",
    "I am interested in a weekend getaway package.",
    "Please send me details of the Murree tour.",
    "I want to book a package for my family.",
    "Can you suggest some adventure trips?"
]

# Generate 100 contact messages
contact_messages = []
for i in range(1, 101):
    first_name = random.choice(first_names)
    last_name = random.choice(last_names)
    name = f"{first_name} {last_name}"
    
    email = f"{first_name.lower()}.{last_name.lower()}{random.randint(1,100)}@{random.choice(email_domains)}"
    
    message = random.choice(messages_pool)
    
    message_count = random.randint(1, 5)
    
    # Random date within last 90 days
    random_days = random.randint(0, 90)
    last_message_date = date.today() - timedelta(days=random_days)
    
    contact_message = {
        "name": name,
        "email": email,
        "message": message
    }
    
    contact_messages.append(contact_message)

# Save to JSON
with open("fh_contact_messages_100.json", "w") as f:
    json.dump(contact_messages, f, indent=4)

print("100 FH Travel contact messages JSON file created successfully!")
