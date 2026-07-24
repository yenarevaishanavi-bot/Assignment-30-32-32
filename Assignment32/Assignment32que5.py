#write a program that deletes all empty files from a specified directory every hour
#The program should 
#Scan the directory recursively
#Detect files whose size is zero bytes
#Delete the empty files
#store deleted file paths in alog file
#Handle permission errors
#test the program only on a sample directory

import os
import schedule
import time
from datetime import datetime

# Function to delete empty files
def DeleteEmptyFiles(path):

    # Check whether the directory exists
    if not os.path.isdir(path):
        print("Invalid directory.")
        return

    logfile = open("DeletedFilesLog.txt", "a")

    logfile.write("\n")
    logfile.write("Scan Time : " +
                  datetime.now().strftime("%d-%m-%Y %I:%M:%S %p") + "\n")

    # Scan the directory recursively
    for foldername, subfolders, filenames in os.walk(path):

        for filename in filenames:

            filepath = os.path.join(foldername, filename)

            try:
                # Check for empty file
                if os.path.getsize(filepath) == 0:
                    os.remove(filepath)

                    logfile.write(filepath + "\n")
                    print(filepath, "Deleted")

            except PermissionError:
                print("Permission denied:", filepath)
                logfile.write("Permission Denied : " + filepath + "\n")

            except Exception as e:
                print("Error:", e)

    logfile.write("-" * 40 + "\n")
    logfile.close()

def main():

    path = input("Enter directory path: ").strip()

    # Schedule the task every 1 hour
    schedule.every(1).hours.do(DeleteEmptyFiles, path)

    print("Empty file deletion scheduler started...")
    print("Press Ctrl+C to stop.")

    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__ == "__main__":
    main()