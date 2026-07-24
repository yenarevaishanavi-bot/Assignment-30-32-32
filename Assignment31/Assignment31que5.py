#Write a program that accepts a directory name from the user and counts the number of files inside it every five minute
#Write the result into:
#DirectoryCountLog.txt
# Directory path
#Number of files
#Date and time

import os
import time
import schedule
from datetime import datetime

# Function to count files and write to log
def DirectoryCount(path):
    count = 0

    # Count only files
    for item in os.listdir(path):
        fullpath = os.path.join(path, item)

        if os.path.isfile(fullpath):
            count += 1

    # Current date and time
    current_time = datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")

    # Write into log file
    with open("DirectoryCountLog.txt", "a") as file:
        file.write("Directory Path : " + path + "\n")
        file.write("Number of Files : " + str(count) + "\n")
        file.write("Date and Time : " + current_time + "\n")
        file.write("-" * 40 + "\n")

    print("Directory information written to DirectoryCountLog.txt")

def main():
    path = input("Enter directory path: ")

    # Schedule every 5 minutes
    schedule.every(5).minutes.do(DirectoryCount, path)

    print("Directory count scheduler started... Press Ctrl+C to stop.")

    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__ == "__main__":
    main()