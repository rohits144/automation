import csv
import os
import sys
from datetime import datetime, timedelta
from collections import defaultdict
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Configuration from environment variables
EMAIL_ADDRESS = os.getenv('EMAIL_ADDRESS')
EMAIL_PASSWORD = os.getenv('EMAIL_PASSWORD')
CSV_FILE = os.getenv('CSV_FILE', 'events.csv')
DAYS_AHEAD = int(os.getenv('DAYS_AHEAD', '10'))

# Validate configuration
if not EMAIL_ADDRESS or not EMAIL_PASSWORD:
    print("✗ Error: EMAIL_ADDRESS and EMAIL_PASSWORD must be set in .env file")
    sys.exit(1)

def read_events_from_csv(filename):
    """Read events from CSV file"""
    events = []
    try:
        with open(filename, 'r') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                events.append(row)
        print(f"✓ Successfully read {len(events)} events from {filename}")
        return events
    except FileNotFoundError:
        print(f"✗ Error: {filename} not found!")
        return []

def get_upcoming_events(events, days_ahead=10):
    """Filter events happening in the next N days"""
    today = datetime.now().date()
    upcoming_events = []
    
    for event in events:
        try:
            event_date = datetime.strptime(event['date'], '%Y-%m-%d').date()
            days_until = (event_date - today).days
            
            if 0 <= days_until <= days_ahead:
                upcoming_events.append({
                    **event,
                    'days_until': days_until,
                    'event_date': event_date
                })
        except ValueError:
            print(f"✗ Warning: Invalid date format in event: {event}")
    
    # Sort by date
    upcoming_events.sort(key=lambda x: x['event_date'])
    return upcoming_events

def categorize_events(events):
    """Group events by category"""
    categorized = defaultdict(list)
    for event in events:
        category = event.get('category', 'Other')
        categorized[category].append(event)
    return dict(categorized)

def create_email_body(categorized_events):
    """Create a nicely formatted email body"""
    if not categorized_events:
        return "No upcoming events in the next 10 days!"
    
    html_body = """
    <html>
        <head>
            <style>
                body { font-family: Arial, sans-serif; color: #333; }
                .header { background-color: #007bff; color: white; padding: 15px; text-align: center; border-radius: 5px; }
                .category { margin-top: 20px; background-color: #f8f9fa; padding: 15px; border-left: 5px solid #007bff; border-radius: 3px; }
                .category-title { font-size: 18px; font-weight: bold; color: #007bff; margin-bottom: 10px; }
                .event { padding: 10px; margin: 8px 0; background-color: white; border-radius: 3px; border: 1px solid #dee2e6; }
                .event-name { font-weight: bold; color: #212529; }
                .event-date { color: #6c757d; font-size: 12px; }
                .event-desc { color: #495057; font-size: 13px; margin-top: 5px; }
                .days-left { background-color: #28a745; color: white; padding: 2px 8px; border-radius: 3px; font-size: 11px; }
                .footer { margin-top: 30px; padding-top: 15px; border-top: 1px solid #dee2e6; color: #6c757d; font-size: 12px; text-align: center; }
            </style>
        </head>
        <body>
            <div class="header">
                <h2>📅 Upcoming Events Reminder</h2>
                <p>Events happening in the next 10 days</p>
            </div>
    """
    
    # Category emojis
    emoji_map = {
        'Birthday': '🎂',
        'Investment': '💰',
        'House Rent': '🏠',
        'Bills': '📄',
        'Other': '📌'
    }
    
    for category, events in categorized_events.items():
        emoji = emoji_map.get(category, '📌')
        html_body += f"""
            <div class="category">
                <div class="category-title">{emoji} {category}</div>
        """
        
        for event in events:
            days_left = event['days_until']
            status = "Today!" if days_left == 0 else f"In {days_left} day{'s' if days_left > 1 else ''}"
            
            html_body += f"""
                <div class="event">
                    <div class="event-name">{event['name']} 
                        <span class="days-left">{status}</span>
                    </div>
                    <div class="event-date">📅 {event['event_date'].strftime('%A, %B %d, %Y')}</div>
                    <div class="event-desc">{event.get('description', 'No description')}</div>
                </div>
            """
        
        html_body += "</div>"
    
    html_body += """
            <div class="footer">
                <p>This is an automated reminder. Please mark your calendar!</p>
            </div>
        </body>
    </html>
    """
    
    return html_body

def send_email(subject, html_body, dry_run=False):
    """Send email with event reminders"""
    if dry_run:
        print("\n" + "=" * 50)
        print("🔍 DRY RUN MODE - Email NOT sent")
        print("=" * 50)
        print(f"\nSubject: {subject}")
        print(f"To: {EMAIL_ADDRESS}")
        print("\n--- EMAIL BODY (HTML) ---\n")
        print(html_body)
        print("\n--- END EMAIL BODY ---\n")
        print("=" * 50)
        return True
    
    try:
        # Create message
        message = MIMEMultipart('alternative')
        message['Subject'] = subject
        message['From'] = EMAIL_ADDRESS
        message['To'] = EMAIL_ADDRESS
        
        # Attach HTML body
        html_part = MIMEText(html_body, 'html')
        message.attach(html_part)
        
        # Send email
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
            server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
            server.send_message(message)
        
        print(f"✓ Email sent successfully to {EMAIL_ADDRESS}!")
        return True
    
    except smtplib.SMTPAuthenticationError:
        print("✗ Error: Authentication failed. Please check your email and app password.")
        return False
    except Exception as e:
        print(f"✗ Error sending email: {str(e)}")
        return False

def main(dry_run=False):
    print("=" * 50)
    print("📧 Event Reminder Email Sender")
    if dry_run:
        print("(DRY RUN MODE)")
    print("=" * 50)
    
    # Read events
    events = read_events_from_csv(CSV_FILE)
    if not events:
        return
    
    # Get upcoming events
    upcoming = get_upcoming_events(events, DAYS_AHEAD)
    print(f"✓ Found {len(upcoming)} upcoming events in the next {DAYS_AHEAD} days")
    
    if not upcoming:
        print("ℹ No events found for the next 10 days.")
        return
    
    # Categorize events
    categorized = categorize_events(upcoming)
    print(f"✓ Events categorized into {len(categorized)} categories")
    
    # Create email body
    html_body = create_email_body(categorized)
    
    # Send email
    subject = f"📅 Event Reminders - Next {DAYS_AHEAD} Days"
    send_email(subject, html_body, dry_run=dry_run)

if __name__ == '__main__':
    # Check for dry_run argument
    dry_run = '--dry-run' in sys.argv or '--dry_run' in sys.argv
    
    main(dry_run=dry_run)