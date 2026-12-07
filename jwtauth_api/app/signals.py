from django.db.models.signals import post_save
from django.dispatch import receiver
from django.core.mail import send_mail
from django.conf import settings
from app.models import User
from twilio.rest import Client
import os
from dotenv import load_dotenv



@receiver(post_save, sender=User)
def welcome_email(sender, instance, created, **kwargs):

    if created:
        send_mail(
            subject="Welcome",
            message="Hello welcome to our application! Thank you for registering",
            from_email="angeljosephads11@gamil.com",
            recipient_list=[instance.email],
            fail_silently=True
        )
    # Download the helper library from https://www.twilio.com/docs/python/install



    load_dotenv()
    account_sid = os.getenv('account_sid')
    auth_token =os.getenv('auth_token')
    client = Client(account_sid, auth_token)

    message = client.messages.create(
        to="+917909138544",
        from_="+17372508034",
        body="sms_appointment_reminders",
    )

    print(message.sid)