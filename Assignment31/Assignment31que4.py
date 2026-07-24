#write a program that creates a new log file after every ten minutes
#The filename should conatin the current date and time
#Example:
#MarvellousLog_25_07_2026_16_30_00.txt
#the file should contain
#Log file created successfully
#Creation Time : 25-07-2026 04:30:00

import schedule
import time
from datetime import datetime

# Function to create log file
def CreateLogFile():
    # Current date and time for filename
    filename = "MarvellousLog_" + datetime.now().strftime("%d_%m_%Y_%H_%M_%S") + ".txt"

    # Current date and time for file content
    current_time = datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")

    # Create and write into the log file
    with open(filename, "w") as file:
        file.write("Log file created successfully\n")
        file.write("Creation Time : " + current_time)

    print(filename, "created successfully.")

def main():
    # Schedule the function every 10 minutes
    schedule.every(10).minutes.do(CreateLogFile)

    print("Log file scheduler started... Press Ctrl+C to stop.")

    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__ == "__main__":
    main()