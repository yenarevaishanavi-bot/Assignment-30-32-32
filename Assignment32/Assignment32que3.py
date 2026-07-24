#Write a program that reads and displays the contents of specified text file every minute
#Handle the following conditions:
#File does not exist
#File is empty
#Permission is denied
#File cannot be opened
import os
import time
import schedule

# Function to read and display file contents
def ReadFile(path):
    try:
        if not os.path.exists(path):
            print("Error: File does not exist.")
            return

        if os.path.getsize(path) == 0:
            print("Error: File is empty.")
            return

        with open(path, "r") as file:
            print("\n----- File Contents -----")
            print(file.read())
            print("-------------------------")

    except PermissionError:
        print("Error: Permission denied.")

    except OSError:
        print("Error: File cannot be opened.")

def main():
    path = input("Enter file path: ").strip()

    # Read the file every 1 minute
    schedule.every(1).minutes.do(ReadFile, path)

    print("File reader started... Press Ctrl+C to stop.")

    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__ == "__main__":
    main()