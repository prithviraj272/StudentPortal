import csv
import os
from datetime import datetime

class AttendanceSystem:
    def __init__(self, filename="attendance.csv"):
        self.filename = filename
        # Create file with headers if it doesn't exist
        if not os.path.exists(self.filename):
            with open(self.filename, mode='w', newline='') as file:
                writer = csv.writer(file)
                writer.writerow(["Date", "Student Name", "Status"])

    def mark_attendance(self, name, status):
        """Appends a new attendance record to the CSV file."""
        date_today = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open(self.filename, mode='a', newline='') as file:
            writer = csv.writer(file)
            writer.writerow([date_today, name, status.capitalize()])
        print(f"✔️ Attendance recorded for {name} ({status})")

    def view_records(self):
        """Reads and displays all records from the CSV file."""
        print(f"\n{'Date':<20} | {'Student Name':<20} | {'Status':<10}")
        print("-" * 55)
        try:
            with open(self.filename, mode='r') as file:
                reader = csv.reader(file)
                next(reader)  # Skip the header row
                for row in reader:
                    if row:
                        print(f"{row[0]:<20} | {row[1]:<20} | {row[2]:<10}")
        except FileNotFoundError:
            print("No records found.")

def main():
    portal = AttendanceSystem()
    
    while True:
        print("\n--- College Student Attendance Portal ---")
        print("1. Mark Attendance (Present/Absent)")
        print("2. View All Attendance Logs")
        print("3. Exit")
        
        choice = input("Enter choice: ")

        if choice == '1':
            name = input("Enter Student Name: ")
            status = input("Enter Status (P for Present / A for Absent): ")
            # Simple shorthand mapping
            status_map = {"p": "Present", "a": "Absent"}
            final_status = status_map.get(status.lower(), status)
            portal.mark_attendance(name, final_status)

        elif choice == '2':
            portal.view_records()

        elif choice == '3':
            print("Closing Portal. Have a great day!")
            break
        else:
            print("Invalid option. Try again.")

if __name__ == "__main__":
    main()