# routes/booking.py
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from datetime import datetime
from models import db, Booking, Package

booking_bp = Blueprint('booking', __name__)

# -----------------------------
# Book a Package
# -----------------------------
@booking_bp.route('/book_package', methods=['POST'])
@jwt_required()
def book_package():
    data = request.get_json()
    user_id = get_jwt_identity()

    # Extract data
    package_id = data.get('package_id')
    booking_date_str = data.get('booking_date')

    # 1️⃣ Validate package
    package = Package.query.get(package_id)
    if not package:
        return jsonify({"error": "Invalid package ID"}), 400

    # 2️⃣ Validate and parse booking date
    try:
        booking_date = datetime.strptime(booking_date_str, '%Y-%m-%d')
        if booking_date < datetime.utcnow():
            return jsonify({"error": "Booking date cannot be in the past"}), 400
    except Exception:
        return jsonify({"error": "Invalid date format. Use YYYY-MM-DD"}), 400

    # 3️⃣ Create booking record
    new_booking = Booking(
        user_id=user_id,
        package_id=package_id,
        booking_date=booking_date
    )

    db.session.add(new_booking)
    db.session.commit()

    return jsonify({
        "message": "Booking successful",
        "booking_id": new_booking.id,
        "status": new_booking.status,
        "user_id": new_booking.user_id,
        "package_id": new_booking.package_id,
        "booking_date": new_booking.booking_date.strftime('%Y-%m-%d')
    }), 201


# -----------------------------
# Get all bookings of logged-in user
# -----------------------------
@booking_bp.route('/my_bookings', methods=['GET'])
@jwt_required()
def get_my_bookings():
    user_id = get_jwt_identity()
    bookings = Booking.query.filter_by(user_id=user_id).all()

    result = []
    for b in bookings:
        result.append({
            "booking_id": b.id,
            "package_id": b.package_id,
            "status": b.status,
            "booking_date": b.booking_date.strftime('%Y-%m-%d')
        })

    return jsonify(result), 200
