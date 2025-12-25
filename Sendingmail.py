import smtplib

# List of email recipients (must be a proper list)
maillist = ["parekhbrijesh901@gmail.com", "payalvasavada81@gmail.com"]

# Gmail login credentials
sender_email = "parekhbrijesh901@gmail.com"
app_password = "hwwhunkkipvepnfr"  # Make sure there are NO spaces

# Email content
message = "Hello babyyyyyy!."

# Send the email to each recipient
for dest in maillist:
    s = smtplib.SMTP('smtp.gmail.com', 587)
    s.starttls()
    s.login(sender_email, app_password)
    s.sendmail(sender_email, dest, message)
    s.quit()
    print(f"Email sent to {dest}")
