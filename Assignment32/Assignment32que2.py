#write a python program that monitorsthe size of a specified file every 30 seconds
#write the following details into:
#FileSizeLog.txt
#File path
#File size in bytes
#Date and time
#Handle the situation where the file does not exists

import os
import time
import schedule
from datetime import datetime

# Function to monitor file size
def FileSizeMonitor(path):

    current_time = datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")

    with open("FileSizeLog.txt", "a") as file:

        if os.path.exists(path):
            size = os.path.getsize(path)

            file.write("File Path : " + path + "\n")
            file.write("File Size : " + str(size) + " bytes\n")
            file.write("Date and Time : " + current_time + "\n")
            file.write("-" * 40 + "\n")

            print("File information written successfully.")

        else:
            file.write("File Path : " + path + "\n")
            file.write("Error : File does not exist.\n")
            file.write("Date and Time : " + current_time + "\n")
            file.write("-" * 40 + "\n")

            print("File does not exist.")

def main():
    path = input("Enter file path: ")

    # Schedule the task every 30 seconds
    schedule.every(30).seconds.do(FileSizeMonitor, path)

    print("File monitoring started... Press Ctrl+C to stop.")

    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__ == "__main__":
    main()