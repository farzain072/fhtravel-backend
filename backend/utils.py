import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from flask_jwt_extended import create_access_token
from datetime import timedelta

# -----------------------
# JWT Token Helper
# -----------------------
def generate_jwt_token(user):
    """
    Create a JWT access token for a given user.
    Token includes id, username, email, and role (in additional claims).
    """
    additional_claims = {
        "username": user.username,
        "email": user.email,
        "role": user.role
    }
    token = create_access_token(
        identity=str(user.id),
        additional_claims=additional_claims,
        expires_delta=timedelta(hours=2)
    )
    return token


# -----------------------
# Email Helper (Optional)
# -----------------------
def send_email(subject, recipient_email, body):
    """
    Send an email using SMTP (e.g., Gmail).
    Requires an app-specific password for Gmail.
    """
    try:
        sender_email = "farzainhaider001@gmail.com"  # Replace with your email
        sender_password = "your-app-password"         # Use Gmail App Password, not your main one

        msg = MIMEMultipart()
        msg['From'] = sender_email
        msg['To'] = recipient_email
        msg['Subject'] = subject
        msg.attach(MIMEText(body, 'html'))

        # Gmail SMTP setup
        with smtplib.SMTP('smtp.gmail.com', 587) as server:
            server.starttls()
            server.login(sender_email, sender_password)
            server.send_message(msg)

        return {"success": True, "message": "Email sent successfully"}

    except Exception as e:
        print(f"❌ Email send error: {e}")
        return {"success": False, "error": str(e)}
