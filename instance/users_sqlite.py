import json
import os
import sys
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker

# -----------------------------
# CONFIG
# -----------------------------
DB_PATH = "sqlite:///E:/Internship/FH Travel_API/instance/fhtravel.db"
JSON_FILE = "E:/Internship/FHTravel_API/instance/Register.json"
# -----------------------------

# Check JSON file
if not os.path.exists(JSON_FILE):
    print(f"❌ JSON file not found at: {JSON_FILE}")
    sys.exit(1)

# Load JSON data
with open(JSON_FILE, "r", encoding="utf-8") as file:
    try:
        users = json.load(file)
    except json.JSONDecodeError as e:
        print(f"❌ Failed to parse JSON file: {e}")
        sys.exit(1)

# -----------------------------
# SQLAlchemy setup
# -----------------------------
Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    username = Column(String, nullable=False)  # Removed unique=True
    email = Column(String, nullable=False)     # Removed unique=True
    password = Column(String, nullable=False)

engine = create_engine(DB_PATH, echo=False)
Base.metadata.create_all(engine)
Session = sessionmaker(bind=engine)
session = Session()

# -----------------------------
# Insert all users
# -----------------------------
for u in users:
    user = User(
        username=u.get("username"),
        email=u.get("email"),
        password=u.get("password")
    )
    session.add(user)

session.commit()
session.close()

print(f"✅ Done! All {len(users)} users added successfully.")
