#Schedule a task that executesevery five minutes
#the task should write the current date and time into a file named
#Marvellous.txt
#new entires should be appended without removing previous entries
#Example file contents
# Task executed at : 25-07-2026 04:30:00 PM
# Task executed at : 25-07-2026 04:35:00 PM

import schedule
import time
import datetime
def WriteToFile():
    fobj = open("Marvellous.txt","a")
    
    current = datetime.datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")
    fobj.write("Task executed at : " + current + "\n")
    fobj.close()
    
    print("Taskexecuted at :",current)
    
schedule.every(5).minutes.do(WriteToFile)

while True:
    schedule.run_pending()
    time.sleep(1)
