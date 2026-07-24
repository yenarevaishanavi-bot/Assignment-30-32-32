#write a script that schedules the following tasks:
#print Lunch Time ! every day at 1.00 PM
#print Wrap up work every day at 6.00PM
#both tasks should be handled by separate functions

import schedule
import time

def LunchTime():
    print("Lunch Time!")

def WrapUpWork():
    print("Wrap up work")

schedule.every().day.at("13:00").do(LunchTime)
schedule.every().day.at("18:00").do(WrapUpWork)

while True:
    schedule.run_pending()
    time.sleep(1)