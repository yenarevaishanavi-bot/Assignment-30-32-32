#write  a program that schedules a function to print:
#coding kar..!
#every 30 minute


import schedule
import time

def Display():
    print("Coding kar !....")
    
schedule.every(30).minutes.do(Display)

while True:
    schedule.run_pending()
    time.sleep(1)