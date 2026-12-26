"""Sends the reminder of an appointment on the channel the patient chose."""
import datetime
import json
import smtplib
import urllib.request
from email.message import EmailMessage

from clinic import settings


def send_reminder(patient, appointment):
    """True when the reminder left, False when it could not or must not be sent."""
    hour = datetime.datetime.now().hour
    if hour >= settings.QUIET_FROM or hour < settings.QUIET_TO:
        return False
    if patient.get("opted_out"):
        return False
    text = f"{patient['name']}, your visit is on {appointment['date']} at {appointment['time']}."
    channel = patient.get("channel", "email")
    if channel == "email":
        if not patient.get("email"):
            return False
        message = EmailMessage()
        message["From"] = settings.SMTP_FROM
        message["To"] = patient["email"]
        message["Subject"] = "Your visit"
        message.set_content(text)
        try:
            with smtplib.SMTP(settings.SMTP_HOST, timeout=10) as smtp:
                smtp.send_message(message)
        except (OSError, smtplib.SMTPException):
            return False
        return True
    elif channel == "sms":
        if not patient.get("phone"):
            return False
        body = json.dumps({"to": patient["phone"], "text": text[:160]}).encode()
        request = urllib.request.Request(settings.SMS_URL, data=body, headers={"Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(request, timeout=10):
                return True
        except OSError:
            return False
    return False
