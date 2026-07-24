#Write a programthat schedules the following message:
#Monday at 9.00 AM start your weekly goals
#Wednesdayat 5.00 PM:Review your weekly progress
#Friday at 6.00 PM :Weekly work completed

#use:
#schedule.every().monday.at(...)
#schedule.every().wednesday.at(...)
#schedule.every().friday.at(...)

import schedule
import time

# Functions
def MondayMessage():
    print("Monday at 9:00 AM : Start your weekly goals")

def WednesdayMessage():
    print("Wednesday at 5:00 PM : Review your weekly progress")

def FridayMessage():
    print("Friday at 6:00 PM : Weekly work completed")

def main():
    # Schedule the tasks
    schedule.every().monday.at("09:00").do(MondayMessage)
    schedule.every().wednesday.at("17:00").do(WednesdayMessage)
    schedule.every().friday.at("18:00").do(FridayMessage)

    print("Weekly scheduler started... Press Ctrl+C to stop.")

    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__ == "__main__":
    main()