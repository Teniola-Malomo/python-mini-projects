import os
from twilio.rest import Client
from users_data_manager import UsersDataManager
import smtplib

TWILIO_SID = os.environ.get("TWILIO_SID")
TWILIO_AUTH_TOKEN = os.environ.get("TWILIO_AUTH_TOKEN")
TWILIO_VIRTUAL_NUMBER = os.environ.get("TWILIO_VIRTUAL_NUMBER")
TWILIO_VERIFIED_NUMBER = os.environ.get("TWILIO_VERIFIED_NUMBER")

class NotificationManager:

    def __init__(self):
        self.client = Client(TWILIO_SID, TWILIO_AUTH_TOKEN)

    def send_sms(self, message):
        message = self.client.messages.create(
            body=message,
            from_=TWILIO_VIRTUAL_NUMBER,
            to=TWILIO_VERIFIED_NUMBER,
        )
        print(message.sid)

    def send_emails(self, message, link=None):
        port = 465
        my_email = os.environ.get("SENDER_EMAIL")
        my_password = os.environ.get("SENDER_EMAIL_PASSWORD")
        users_data_manger = UsersDataManager()
        receiver_emails = users_data_manger.get_users_emails()

        server = smtplib.SMTP_SSL("smtp.gmail.com", port)
        server.login(my_email, my_password)
        message = message.encode('utf-8')
        for email in receiver_emails:
          server.sendmail(my_email, [email], message)
