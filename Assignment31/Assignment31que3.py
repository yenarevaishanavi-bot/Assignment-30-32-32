# Write a program that scans a specified directory every minute
#The task should display:
#Directory name
#Number of files 
#Numbr of subdirectories
#Date and time of scanning
#use the os module
#Example output:
#Directory Scanned : E:/Data
#Total Files: 15
#Total Subdirectories:4
#scan time : 25-07-2026 04:30:00 PM
import os
import time
import schedule
from datetime import datetime

# Function to scan the directory
def ScanDirectory(path):
    files = 0
    directories = 0

    # Scan the directory
    for item in os.listdir(path):
        fullpath = os.path.join(path, item)

        if os.path.isfile(fullpath):
            files += 1
        elif os.path.isdir(fullpath):
            directories += 1

    # Current date and time
    current_time = datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")

    # Display details
    print("\n-------------------------------")
    print("Directory Scanned :", path)
    print("Total Files :", files)
    print("Total Subdirectories :", directories)
    print("Scan Time :", current_time)
    print("-------------------------------")

def main():
    path = input("Enter directory path: ")

    # Schedule the scanning every 1 minute
    schedule.every(1).minutes.do(ScanDirectory, path)

    print("Directory scanning started... Press Ctrl+C to stop.")

    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__ == "__main__":
    main()