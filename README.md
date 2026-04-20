# 🎂 Birthday Wisher

A Python automation project that automatically sends personalized birthday emails to people on their special day.

## What It Does

The script runs daily and checks if today matches any birthday in the `birthdays.csv` file. If it finds a match, it picks a random letter template, personalizes it with the person's name, and sends them an email automatically.

## Project Structure

```
birthday-wisher/
│
├── main.py
├── birthdays.csv
└── letter_templates/
    ├── letter_1.txt
    ├── letter_2.txt
    └── letter_3.txt
```

## birthdays.csv Format

```
name,email,year,month,day
John,john@gmail.com,1990,4,20
```

## letter_templates Format

Each letter template should contain `[NAME]` placeholder which gets replaced with the birthday person's actual name:

```
Dear [NAME],

Wishing you a wonderful birthday!
```

## Setup

1. Clone the repository
2. Install dependencies:
```bash
pip install pandas
```
3. Create a Gmail **App Password**:
   - Go to [myaccount.google.com/apppasswords](https://myaccount.google.com/apppasswords)
   - Enable 2-Step Verification if not already on
   - Generate a new App Password and copy it

4. Add your email and App Password in `main.py`:
```python
my_email = "your@gmail.com"
password = "your-app-password"
```

5. Fill in `birthdays.csv` with the people you want to wish

## How to Run Automatically Every Day

To make this script run daily without manual effort, use a task scheduler:

**Windows:** Task Scheduler

**Mac/Linux:** Cron job:
```bash
0 9 * * * python /path/to/main.py
```
This runs the script every day at 9:00 AM.

## Technologies Used

- `datetime` — to get today's date and compare with birthdays
- `pandas` — to read and work with the CSV file
- `random` — to pick a random letter template
- `smtplib` — to send the email via Gmail's SMTP server