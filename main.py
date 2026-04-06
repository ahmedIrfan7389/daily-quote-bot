import datetime as dt
import os
import random
import smtplib

my_email = os.environ.get("MY_EMAIL") or ""
password = os.environ.get("MY_PASSWORD") or ""

now = dt.datetime.now()
day_of_week = now.weekday()

# Open the file and pick a quote ONLY if it's Sunday
with open("quotes.txt") as quotes_file:
    quotes_list = quotes_file.readlines()

quote_of_the_day = random.choice(quotes_list)

with smtplib.SMTP("smtp.gmail.com") as connection:
    connection.starttls()  # To encrypt the connection
    connection.login(user=my_email, password=password)
    connection.sendmail(
        from_addr=my_email,
        to_addrs=my_email,
        msg=f"Subject:Quote of The Day\n\n{quote_of_the_day}",
    )
