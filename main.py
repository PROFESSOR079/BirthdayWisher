import datetime as dt
import pandas
import random
import smtplib

my_email = "iva290386@gmail.com"
password = "#### #### ####"

today = (dt.datetime.now().month, dt.datetime.now().day)

data = pandas.read_csv("birthdays.csv")

birthdays_dict = {
    (data_row["month"], data_row["day"]): data_row for (index, data_row) in data.iterrows()
}

if today in birthdays_dict:
    random_num = random.randint(1,3)
    with open(f"letter_templates/letter_{random_num}.txt") as letter_file:
        birthday_person = birthdays_dict[today]
        letter = letter_file.read()
        new_letter = letter.replace("[NAME]", birthday_person["name"])

    with smtplib.SMTP("smtp.gmail.com", 587) as connection:
        connection.starttls()
        connection.login(user=my_email, password=password)
        connection.sendmail(
            from_addr=my_email,
            to_addrs= birthday_person["email"],
            msg= new_letter
        )
    print("Letter successfully sent!!!!!!")
else:
    print("Nobody has birthday today!!!!!!!")

