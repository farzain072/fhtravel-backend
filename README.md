# 🧳 FH Travel Backend API

[![Python](https://img.shields.io/badge/Python-3.13-blue)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-2.3-lightgrey)](https://flask.palletsprojects.com/)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)

FH Travel Backend API is a **RESTful API** built with **Python** and **Flask** to manage travel packages, bookings, and user interactions. It provides secure user authentication, CRUD operations, and contact management for a seamless travel service experience.  

---

## 🛠️ Technologies Used
- **Python 3.13**
- **Flask** – Lightweight web framework
- **Flask-SQLAlchemy** – ORM for database management
- **Flask-JWT-Extended** – JWT-based authentication
- **Flask-Bcrypt** – Password hashing
- **Flask-CORS** – Cross-Origin Resource Sharing
- **SQLite/PostgreSQL** – Database (configurable for cloud)
- **Postman** – API testing

---

## 🚀 Features
- 🔑 User registration & JWT-based authentication  
- 🗺️ CRUD operations for travel packages  
- 📅 Booking management  
- 📧 Contact message handling  
- 👨‍💻 Admin dashboard APIs  
- 🔒 Secure password hashing & JWT authorization  

---

## 💻 How to Run Locally
```bash
# Clone the repository
git clone https://github.com/your-username/fh-travel-backend.git
cd fh-travel-backend

# Create virtual environment
python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows

# Install dependencies
pip install -r requirements.txt
