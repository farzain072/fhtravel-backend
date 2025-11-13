# models.py
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime, timedelta, date
from sqlalchemy import Column, Integer, String, Text, Numeric, DateTime, ForeignKey

db = SQLAlchemy()

# -----------------------
# User Model
# -----------------------
class User(db.Model):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True)
    username = Column(String(50), nullable=False, unique=True)
    email = Column(String(120), nullable=False, unique=True)
    password = Column(String(200), nullable=False)
    role = Column(String(20), default='user')
    created_at = Column(DateTime, default=datetime.utcnow)

    # Password reset fields (optional)
    reset_token = Column(String(100), nullable=True, unique=True)
    reset_token_expiry = Column(DateTime, nullable=True)

    def __repr__(self):
        return f"<User '{self.username}'>"

    # Generate password reset token
    def generate_reset_token(self):
        import secrets
        self.reset_token = secrets.token_urlsafe(32)
        self.reset_token_expiry = datetime.utcnow() + timedelta(minutes=30)
        return self.reset_token

    # Verify password reset token
    @staticmethod
    def verify_reset_token(token):
        user = User.query.filter_by(reset_token=token).first()
        if user and user.reset_token_expiry and user.reset_token_expiry > datetime.utcnow():
            return user
        return None


# -----------------------
# Package Model
# -----------------------
class Package(db.Model):
    __tablename__ = 'packages'

    id = Column(Integer, primary_key=True)
    title = Column(String(100), nullable=False)
    description = Column(Text, nullable=False)
    price = Column(Numeric(10, 2), nullable=False)
    duration = Column(String(50))
    image = Column(String(255))
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    def __repr__(self):
        return f"<Package '{self.title}'>"


# -----------------------
# Booking Model
# -----------------------
class Booking(db.Model):
    __tablename__ = 'bookings'

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    package_id = Column(Integer, ForeignKey('packages.id'), nullable=False)
    booking_date = Column(DateTime, default=datetime.utcnow, nullable=False)
    status = Column(String(50), default='Pending')

    # Relationships
    user = db.relationship('User', backref='bookings', lazy=True)
    package = db.relationship('Package', backref='bookings', lazy=True)

    def __repr__(self):
        return f"<Booking {self.id}: User {self.user_id} -> Package {self.package_id}>"


# -----------------------
# Contact Message Model
# -----------------------
class ContactMessage(db.Model):
    __tablename__ = 'contact_messages'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), nullable=False)
    message = db.Column(db.Text, nullable=True)
    message_count = db.Column(db.Integer, default=0)
    last_message_date = db.Column(db.Date, default=date.today)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    def __repr__(self):
        return f"<ContactMessage from {self.name} | Email: {self.email}>"