from twilio.rest import Client
from datetime import datetime
import time

# Twilio credentials
account_sid = "YOUR_ACCOUNT_SID"
auth_token = "YOUR_AUTH_TOKEN"

client = Client(account_sid, auth_token)

# Send message function
def send_message(recipient_number, message_body):
    try:
        message = client.messages.create(
            from_='whatsapp:Twilio Sandbox Number',  
            body=message_body,
            to=f'whatsapp:{recipient_number}'
        )
        print(f"Message sent successfully! SID: {message.sid}")
    except Exception as e:
        print("Error occurred:", e)

# User input
name = input("Enter the Recipient name: ")
recipient_number = input("Enter recipient WhatsApp number with country code (Eg. +91XXXXXXXXXX): ")
message_body = input(f"Enter the message you want to send to {name}: ")

# Date & Time input
date_str = input("Enter the date (YYYY-MM-DD): ")
time_str = input("Enter the time (HH:MM in 24-hour format): ")

# Convert to datetime
try:
    schedule_datetime = datetime.strptime(f'{date_str} {time_str}', "%Y-%m-%d %H:%M")
except ValueError:
    print("Invalid date/time format!")
    exit()

current_datetime = datetime.now()

# Calculate delay
delay_seconds = (schedule_datetime - current_datetime).total_seconds()

if delay_seconds <= 0:
    print("The specified time is in the past. Please enter a future time.")
else:
    print(f"Message scheduled for {schedule_datetime}")

    # Wait until scheduled time
    time.sleep(delay_seconds)

    # Send message
    send_message(recipient_number, message_body)