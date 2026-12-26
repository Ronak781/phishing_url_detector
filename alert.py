import smtplib

def send_warning_email(url, name, user_email):
    sender_email = "ronak@gmail.com"
    app_password = "your_16_letter_app_password"
    default_it_email = "tomail@gmail.com"

    if name == "":
        name = "User"

    if user_email == "":
        receiver_email = default_it_email
    else:
        receiver_email = user_email

    message = f"Subject: Phishing Alert!\n\nHello {name},\n\nWarning! A phishing link was detected:\n{url}"

    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(sender_email, app_password)
        server.sendmail(sender_email, receiver_email, message)
        server.quit()
        print("Warning email sent to:", receiver_email)
    except Exception as e:
        print("Email failed:", e)
