import smtplib
from email.message import EmailMessage 
from mail_read import emails_extract
import mail_read
def email_alert(subject, body, sender, receiver, password):
    msg = EmailMessage()
    msg.set_content(body)

    user = sender
    pwd = password
    msg['Subject'] = subject
    msg['From'] = sender
    msg['To'] = receiver

    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.starttls()
    try:
        server.login(user, pwd)
        #print("Logged in successfully.")
        server.send_message(msg)
        #print("Email sent successfully.")
    except smtplib.SMTPAuthenticationError:
        print("Authentication failed. Please check your credentials.")
    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        server.quit()

if __name__=='__main__':
    mails_ext=mail_read.emails_extract();

    for mail in mails_ext:
        sender = "valo.shoto@gmail.com"
        receiver = mail
        password = "gtxq eyqs byzv hwmr"
        subject = "Test Email"
        body = "This is a test email from Debojyoti. \nHappy Dashing! Please ignore this email. This is just a test email."

        email_alert(subject, body, sender, receiver, password)