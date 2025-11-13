# routes/contact.py
from flask import Blueprint, request, jsonify
from models import db, ContactMessage
from datetime import datetime, date

contact_bp = Blueprint('contact_bp', __name__)

# ------------------------------
# 1️⃣ Add new contact message
# ------------------------------
@contact_bp.route('/', methods=['POST'])
def add_contact_message():
    data = request.get_json()
    name = data.get('name')
    email = data.get('email')
    message = data.get('message')

    # Required fields check
    if not all([name, email, message]):
        return jsonify({"error": "All fields are required"}), 400

    # Count how many messages this email sent today
    today_count = ContactMessage.query.filter_by(email=email, last_message_date=date.today()).count()
    if today_count >= 3:
        return jsonify({"error": "You can only send 3 messages per day."}), 429

    # Create new message row
    new_message = ContactMessage(
        name=name,
        email=email,
        message=message,
        message_count=1,
        last_message_date=date.today(),
        created_at=datetime.utcnow()
    )
    db.session.add(new_message)
    db.session.commit()

    return jsonify({
        "message": "Your message has been received successfully!",
        "id": new_message.id
    }), 201

# ------------------------------
# 2️⃣ Get all contact messages (Admin)
# ------------------------------
@contact_bp.route('/', methods=['GET'])
def get_all_messages():
    messages = ContactMessage.query.order_by(ContactMessage.created_at.desc()).all()
    results = [
        {
            "id": msg.id,
            "name": msg.name,
            "email": msg.email,
            "message": msg.message,
            "message_count": msg.message_count,
            "last_message_date": msg.last_message_date.strftime("%Y-%m-%d"),
            "created_at": msg.created_at.strftime("%Y-%m-%d %H:%M:%S")
        }
        for msg in messages
    ]
    return jsonify(results), 200

# ------------------------------
# 3️⃣ Get single message by ID
# ------------------------------
@contact_bp.route('/<int:message_id>', methods=['GET'])
def get_message_by_id(message_id):
    msg = ContactMessage.query.get(message_id)
    if not msg:
        return jsonify({"error": "Message not found"}), 404

    result = {
        "id": msg.id,
        "name": msg.name,
        "email": msg.email,
        "message": msg.message,
        "message_count": msg.message_count,
        "last_message_date": msg.last_message_date.strftime("%Y-%m-%d"),
        "created_at": msg.created_at.strftime("%Y-%m-%d %H:%M:%S")
    }
    return jsonify(result), 200

# ------------------------------
# 4️⃣ Delete message by ID (Admin)
# ------------------------------
@contact_bp.route('/<int:message_id>', methods=['DELETE'])
def delete_message(message_id):
    msg = ContactMessage.query.get(message_id)
    if not msg:
        return jsonify({"error": "Message not found"}), 404

    db.session.delete(msg)
    db.session.commit()
    return jsonify({"message": "Message deleted successfully"}), 200
