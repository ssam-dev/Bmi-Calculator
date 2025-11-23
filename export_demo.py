"""
Demo script showing how to export BMI history data to CSV file.
This demonstrates the Export CSV feature without needing the GUI.
"""

import csv
from datetime import datetime
import os

def load_history():
    """Load all BMI history entries from CSV file."""
    csv_file = "bmi_history.csv"
    history = []
    
    if not os.path.exists(csv_file):
        return history
    
    try:
        with open(csv_file, mode='r', newline='') as file:
            reader = csv.reader(file)
            next(reader, None)  # Skip header row
            for row in reader:
                if row:  # Check if row is not empty
                    history.append(tuple(row))
    except IOError as e:
        print(f"Error reading history: {e}")
    
    return history

def export_history_demo():
    """
    Export history to a new CSV file with timestamp.
    This is what happens when you click "Export CSV" in the GUI.
    """
    history = load_history()
    
    if not history:
        print("No history to export!")
        return
    
    # Create export filename with timestamp
    export_filename = f"bmi_history_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    
    try:
        with open(export_filename, mode='w', newline='') as file:
            writer = csv.writer(file)
            # Write header
            writer.writerow(["Date", "BMI Value", "Category"])
            # Write all history entries
            writer.writerows(history)
        
        print(f"✓ Export Successful!")
        print(f"✓ File created: {export_filename}")
        print(f"✓ Location: {os.path.abspath(export_filename)}")
        print(f"✓ Records exported: {len(history)}")
        print()
        print("Contents of exported file:")
        print("-" * 50)
        with open(export_filename, mode='r') as file:
            print(file.read())
    except IOError as e:
        print(f"✗ Failed to export: {e}")

if __name__ == "__main__":
    print("=" * 60)
    print("BMI HISTORY EXPORT DEMO")
    print("=" * 60)
    print()
    
    print("Original history file (bmi_history.csv):")
    print("-" * 50)
    with open("bmi_history.csv", mode='r') as file:
        print(file.read())
    
    print()
    print("Exporting to backup file...")
    print()
    export_history_demo()
