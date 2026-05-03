import csv
from datetime import datetime, timedelta
import random

def generate_dummy_events(filename='events.csv'):
    """Generate a CSV file with dummy event data"""
    
    # Sample events with different categories
    events = [
        {'date': '2026-05-10', 'name': 'Alice Birthday', 'category': 'Birthday', 'description': 'Alice turns 30'},
        {'date': '2026-05-08', 'name': 'Car Insurance Payment', 'category': 'Investment', 'description': 'Annual car insurance due'},
        {'date': '2026-05-05', 'name': 'House Rent Payment', 'category': 'House Rent', 'description': 'Monthly rent payment'},
        {'date': '2026-05-12', 'name': 'Bob Birthday', 'category': 'Birthday', 'description': 'Bob turns 25'},
        {'date': '2026-05-15', 'name': 'Mutual Fund Investment', 'category': 'Investment', 'description': 'Monthly SIP investment'},
        {'date': '2026-05-06', 'name': 'Electricity Bill', 'category': 'Bills', 'description': 'Monthly electricity bill'},
        {'date': '2026-05-09', 'name': 'Carol Birthday', 'category': 'Birthday', 'description': 'Carol turns 28'},
        {'date': '2026-05-14', 'name': 'Internet Bill', 'category': 'Bills', 'description': 'Internet bill payment'},
        {'date': '2026-05-20', 'name': 'Stock Market Investment', 'category': 'Investment', 'description': 'Quarterly stock purchase'},
        {'date': '2026-05-11', 'name': 'Water Bill', 'category': 'Bills', 'description': 'Monthly water bill'},
    ]
    
    # Write to CSV file
    with open(filename, 'w', newline='') as csvfile:
        fieldnames = ['date', 'name', 'category', 'description']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        
        writer.writeheader()
        writer.writerows(events)
    
    print(f"✓ Dummy CSV file '{filename}' created successfully!")

if __name__ == '__main__':
    generate_dummy_events()