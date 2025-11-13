# routes/auth.py
from flask import Blueprint, request, jsonify
from flask_bcrypt import Bcrypt
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from datetime import timedelta
from models import db, User
from utils import generate_jwt_token  # 🔹 to use centralized JWT creation

auth_bp = Blueprint('auth', __name__)
bcrypt = Bcrypt()

# -----------------------
# Register New User
# -----------------------
@auth_bp.route('/register', methods=['POST'])
def register_user():
    """
    Register a new user.
    Required fields: username, email, password
    """
    data = request.get_json()
    if not data:
        return jsonify({"error": "Missing JSON data"}), 400

    username = data.get('username', '').strip()
    email = data.get('email', '').strip().lower()
    password = data.get('password')

    # Validation checks
    if not all([username, email, password]):
        return jsonify({"error": "All fields (username, email, password) are required"}), 400

    if User.query.filter_by(email=email).first():
        return jsonify({"error": "Email already exists"}), 400
    
    role = "admin" if username.lower() == "admin" else "user"


    # Create and save new user
    hashed_pw = bcrypt.generate_password_hash(password).decode('utf-8')
    new_user = User(username=username, email=email, password=hashed_pw, role=role)
    db.session.add(new_user)
    db.session.commit()

    print(f"✅ New user registered: {username} ({email})")

    return jsonify({
        "message": "User registered successfully",
        "user": {
            "id": new_user.id,
            "username": new_user.username,
            "email": new_user.email,
            "role": new_user.role
        }
    }), 201


# -----------------------
# Login User & Get JWT
# -----------------------
@auth_bp.route('/login', methods=['POST'])
def login_user_api():
    """
    Login user and generate a JWT token (valid for 2 hours).
    """
    data = request.get_json()
    if not data:
        return jsonify({"error": "Missing JSON data"}), 400

    email = data.get('email', '').strip().lower()
    password = data.get('password')

    if not all([email, password]):
        return jsonify({"error": "Email and password are required"}), 400

    user = User.query.filter_by(email=email).first()
    if not user or not bcrypt.check_password_hash(user.password, password):
        return jsonify({"error": "Invalid email or password"}), 401

    # Generate JWT using utils.py helper
    access_token = generate_jwt_token(user)

    print(f"🔐 User logged in: {user.username} ({email})")

    return jsonify({
        "message": "Login successful",
        "token": access_token,
        "user": {
            "id": user.id,
            "username": user.username,
            "email": user.email,
            "role": user.role
        }
    }), 200


# -----------------------
# Get Current Logged-In User
# -----------------------
@auth_bp.route('/me', methods=['GET'])
@jwt_required()
def get_current_user():
    """
    Return details of the currently authenticated user.
    """
    current_user = get_jwt_identity()

    return jsonify({
        "message": "Authenticated user fetched successfully",
        "current_user": current_user
    }), 200
