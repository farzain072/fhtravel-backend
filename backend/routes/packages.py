# routes/packages.py
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from datetime import datetime
from models import db, Package, Booking

packages_bp = Blueprint('packages', __name__)

# -----------------------
# Get All Packages (Public)
# -----------------------
@packages_bp.route('/', methods=['GET'])
def get_packages():
    packages = Package.query.all()
    package_list = [{
        "id": p.id,
        "title": p.title,
        "price": float(p.price),
        "duration": p.duration,
        "description": p.description,
        "created_at": p.created_at.strftime('%Y-%m-%d')
    } for p in packages]

    return jsonify({
        "message": "Packages fetched successfully",
        "packages": package_list
    }), 200


# -----------------------
# Book a Package (Protected)
# -----------------------
@packages_bp.route('/book/<int:package_id>', methods=['POST'])
@jwt_required()
def book_package(package_id):
    current_user = get_jwt_identity()
    data = request.get_json()

    if not data:
        return jsonify({"error": "Missing JSON data"}), 400

    booking_date_str = data.get('booking_date')
    if not booking_date_str:
        return jsonify({"error": "booking_date is required"}), 400

    # Validate date format
    try:
        booking_date = datetime.strptime(booking_date_str, '%Y-%m-%d')
    except ValueError:
        return jsonify({"error": "Invalid date format. Use YYYY-MM-DD"}), 400

    package = Package.query.get(package_id)
    if not package:
        return jsonify({"error": "Package not found"}), 404

    # Create new booking
    new_booking = Booking(
        user_id=current_user['id'],
        package_id=package.id,
        booking_date=booking_date,
        status='Pending'
    )

    db.session.add(new_booking)
    db.session.commit()

    print(f"[BOOKING] User {current_user['email']} booked package {package.title}")

    return jsonify({
        "message": "Booking successful",
        "booking": {
            "id": new_booking.id,
            "package_title": package.title,
            "booking_date": new_booking.booking_date.strftime('%Y-%m-%d'),
            "status": new_booking.status
        }
    }), 201


# -----------------------
# User Bookings (Protected)
# -----------------------
@packages_bp.route('/bookings', methods=['GET'])
@jwt_required()
def get_user_bookings():
    current_user = get_jwt_identity()
    bookings = Booking.query.filter_by(user_id=current_user['id']).all()

    if not bookings:
        return jsonify({"message": "No bookings found"}), 200

    booking_list = [{
        "id": b.id,
        "package_title": b.package.title,
        "booking_date": b.booking_date.strftime('%Y-%m-%d'),
        "status": b.status
    } for b in bookings]

    return jsonify({
        "message": "User bookings fetched successfully",
        "bookings": booking_list
    }), 200
