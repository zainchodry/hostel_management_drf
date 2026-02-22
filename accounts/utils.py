from django.core.mail import send_mail
from django.conf import settings


def send_otp_email(email, otp):
    subject = "Your Password Reset OTP"
    message = f"""
Hello,

Your password reset OTP is: {otp}

This OTP will expire in 5 minutes.

If you did not request this, please ignore this email.

Regards,
Hostel Management Team
"""

    send_mail(
        subject,
        message,
        settings.DEFAULT_FROM_EMAIL,
        [email],
        fail_silently=False,
    )