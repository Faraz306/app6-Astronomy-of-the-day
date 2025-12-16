import smtplib
import ssl

def send_email(message):
    host = 'smtp.gmail.com'
    port = 465
    user_name = "farazyamaan@gmail.com"
    password = "yawc fhch xcgt wwou"
    receiver = "farazyamaan@gmail.com"

    context = ssl.create_default_context()

    msg = f"Subject: News Update\n\n{message}".encode("utf-8")

    with smtplib.SMTP_SSL(host, port, context=context) as server:
        server.login(user_name, password)
        server.sendmail(user_name, receiver, msg)
