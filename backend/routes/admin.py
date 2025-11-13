# routes/admin.py
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity, get_jwt
from models import db, User, Package, Booking, ContactMessage

# ✅ Define Blueprint before using it
admin_bp = Blueprint('admin', __name__)

# -----------------------
# Admin Dashboard
# -----------------------
@admin_bp.route('/dashboard', methods=['GET'])
@jwt_required()
def admin_dashboard():
    current_user_id = get_jwt_identity()
    claims = get_jwt()

    if claims.get('role') != 'admin':
        return jsonify({"error": "Access denied"}), 403

    stats = {
        "total_users": User.query.count(),
        "total_packages": Package.query.count(),
        "total_bookings": Booking.query.count(),
        "total_messages": ContactMessage.query.count()
    }

    return jsonify({
        "message": "Admin dashboard stats fetched successfully",
        "stats": stats
    }), 200


# -----------------------
# Add New Package (with duplicate check)
# -----------------------
@admin_bp.route('/add_package', methods=['POST'])
@jwt_required()
def add_package():
    current_user_id = get_jwt_identity()
    claims = get_jwt()

    if claims.get('role') != 'admin':
        return jsonify({"error": "Access denied"}), 403

    data = request.get_json()
    if not data:
        return jsonify({"error": "Missing JSON data"}), 400

    title = data.get('title')
    description = data.get('description')
    price = data.get('price')
    duration = data.get('duration')

    # ✅ Validate required fields
    if not all([title, description, price]):
        return jsonify({"error": "Missing required fields"}), 400

    # ✅ Validate price
    try:
        price = float(price)
    except (TypeError, ValueError):
        return jsonify({"error": "Price must be a valid number"}), 400

    # ⚠️ Duplicate Check
    existing_package = Package.query.filter_by(title=title).first()
    if existing_package:
        return jsonify({
            "error": "Package with this title already exists",
            "existing_package_id": existing_package.id
        }), 409

    # ✅ Create and save new package
    new_package = Package(
        title=title,
        description=description,
        price=price,
        duration=duration
    )
    db.session.add(new_package)
    db.session.commit()

    print(f"[ADMIN ACTION] {claims.get('email')} added package: {title}")

    return jsonify({
        "message": "Package added successfully",
        "package": {
            "id": new_package.id,
            "title": new_package.title,
            "description": new_package.description,
            "price": float(new_package.price),
            "duration": new_package.duration,
            "created_at": new_package.created_at
        }
    }), 201
   