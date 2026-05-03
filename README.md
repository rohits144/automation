# 📅 Event Reminder Email Sender

A Python script that reads events from a CSV file and sends categorized email reminders for upcoming events in the next 10 days.

## Features

- ✅ Reads events from CSV file
- ✅ Sends beautifully formatted HTML emails
- ✅ Categorizes events (Birthday, Investment, House Rent, Bills, etc.)
- ✅ Dry-run mode for testing
- ✅ Scheduled daily runs (9 AM, 2 PM, 7 PM)
- ✅ Secure environment variable configuration
- ✅ Easy to customize

## Project Structure

automation/
├── send_event_reminder.py # Main script
├── generate_events.py # Script to generate dummy CSV data
├── events.csv # Event data (will be created)
├── .env # Environment variables (DO NOT commit)
├── .gitignore # Git ignore rules
├── requirements.txt # Python dependencies
└── README.md # This file


## Prerequisites

- Python 3.7+
- pip (Python package manager)
- Gmail account with App Password enabled

## Step-by-Step Setup Guide

### Step 1: Clone/Setup the Project

```bash
cd /home/rohit/projects/automation

pip install -r requirements.txt

Or install manually:

pip install python-dotenv

Step 3: Set Up Gmail App Password
Go to myaccount.google.com/apppasswords
Select Mail and your device type (Windows Computer, Mac, Linux, etc.)
Copy the 16-character password generated
Keep this password safe - you'll need it in the next step

Step 4: Configure Environment Variables

Create a .env file in the project directory:


Edit .env and add your credentials:

EMAIL_ADDRESS=abc@gmail.com
EMAIL_PASSWORD=your_16_char_app_password_here
CSV_FILE=events.csv
DAYS_AHEAD=10

⚠️ IMPORTANT: Never commit .env to git. It's already in .gitignore.

Step 5: Generate Sample Events

python generate_events.py

This creates events.csv with dummy data. You can edit this file to add your own events.

Step 6: Test the Script
Test with dry-run mode (no email sent):

python send_event_reminder.py --dry-run

This will print the email HTML to the terminal for you to review.

Send a real email:

python send_event_reminder.py --dry-run

CSV File Format
The events.csv file should have the following columns:

date	name	category	description
2026-05-10	Alice Birthday	Birthday	Alice turns 30
2026-05-05	House Rent	House Rent	Monthly rent payment
2026-05-15	Mutual Fund	Investment	Monthly SIP
Date Format: YYYY-MM-DD

Categories: Birthday, Investment, House Rent, Bills, Other

Usage
Basic Usage


Scheduling (Automatic Daily Runs)
Option 1: Cron (Linux/Mac - Recommended)
Open crontab:

crontab -e

Add these lines:

# 9 AM
0 9 * * * cd /home/rohit/projects/automation && /usr/bin/python3 send_event_reminder.py >> /home/rohit/projects/automation/logs/cron.log 2>&1

# 2 PM
0 14 * * * cd /home/rohit/projects/automation && /usr/bin/python3 send_event_reminder.py >> /home/rohit/projects/automation/logs/cron.log 2>&1

# 7 PM
0 19 * * * cd /home/rohit/projects/automation && /usr/bin/python3 send_event_reminder.py >> /home/rohit/projects/automation/logs/cron.log 2>&1

Create logs directory:

mkdir -p /home/rohit/projects/automation/logs

Verify cron jobs:

crontab -l

Security Notes
✅ Never commit .env file to git
✅ Use Gmail App Password, not your main password
✅ Keep .gitignore updated
✅ Review .env file before sharing code
License
Open source - feel free to modify and use

Support
For issues or questions, check:

.env file configuration
CSV file format
Cron/Timer syntax
Gmail App Password settings
