from flask import Flask, jsonify
from flask_bcrypt import Bcrypt
from flask_jwt_extended import JWTManager
from flask_cors import CORS  
from flask_mail import Mail
from models import db
from routes.auth import auth_bp
from routes.booking import booking_bp
from routes.packages import packages_bp
from routes.admin import admin_bp
from routes.contact import contact_bp  
from datetime import datetime, date 

# -----------------------
# App Initialization
# -----------------------
app = Flask(__name__)
CORS(app)
bcrypt = Bcrypt(app)
jwt = JWTManager(app)
mail = Mail(app)

# -----------------------
# Configuration
# -----------------------
app.config['SECRET_KEY'] = 'supersecretkey123'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///fhtravel.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['JWT_SECRET_KEY'] = 'fhtravelsjwtsecret'

# -----------------------
# Flask-Mail Configuration
# -----------------------
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'patani6266@gmail.com'
app.config['MAIL_PASSWORD'] = 'iftf jius wyyf oata'
app.config['MAIL_DEFAULT_SENDER'] = 'patani6266@gmail.com'

mail = Mail(app)

# -----------------------
# Initialize Database
# -----------------------
with app.app_context():
    db.init_app(app)
    db.create_all()
    print("✅ Database initialized successfully: fhtravel.db")

# -----------------------
# Register Blueprints
# -----------------------
app.register_blueprint(auth_bp, url_prefix='/api/auth')
app.register_blueprint(packages_bp, url_prefix='/api/packages')
app.register_blueprint(admin_bp, url_prefix='/api/admin')
app.register_blueprint(booking_bp, url_prefix='/api/booking')
app.register_blueprint(contact_bp , url_prefix='/api/contact')

# -----------------------
# JWT Error Handlers
# -----------------------
@jwt.unauthorized_loader
def missing_token_callback(error):
    return jsonify({"error": "Missing or invalid JWT token"}), 401

@jwt.invalid_token_loader
def invalid_token_callback(error):
    return jsonify({"error": "Invalid JWT token"}), 422

# -----------------------
# Home Route (For Testing)
# -----------------------
@app.route('/', methods=['GET'])
def home():
    return jsonify({
        "message": "🚀 FH Travels API is running successfully!",
        "routes": {
            "register": "/api/auth/register",
            "login": "/api/auth/login",
            "packages": "/api/packages/",
            "book_package": "/api/booking/book_package",
            "user_bookings": "/api/booking/my_bookings",
            "admin_dashboard": "/api/admin/dashboard",
            "add_package": "/api/admin/add_package",
            "contact": "/api/contact"
        }
    }), 200

# -----------------------
# Run Server
# -----------------------
if __name__ == '__main__':
    app.run(debug=True)
