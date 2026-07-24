#write a python program that displays the current date and time after every one minute
#use the datetime module
#expected output: current Date and Time :

import schedule
import time
import datetime

def DisplayDateTime():
    current = datetime.datetime.now()
    print("current Date and Time is:",current)

schedule.every(1).minutes.do(DisplayDateTime)  
while True:
    schedule.run_pending()
    time.sleep(1)