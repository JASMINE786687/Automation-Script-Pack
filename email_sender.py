import smtplib
from email.message import EmailMessage

try:
    msg = EmailMessage()
    msg.set_content("This is an automated email sent using Python.")
    msg["Subject"] = "Automation Script Test"
    msg["From"] = "your_email@gmail.com"
    msg["To"] = "receiver_email@gmail.com"

    server = smtplib.SMTP_SSL("smtp.gmail.com", 465)
    server.login("your_email@gmail.com", "your_app_password")
    server.send_message(msg)
    server.quit()

    print("Email sent successfully!")

except smtplib.SMTPAuthenticationError:
    print("Authentication failed!")
except Exception as e:
    print("Error:", e)
