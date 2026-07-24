#Write a python program that prints:
#Jay Ganesh ....
#every two second
#use schedule.every(2)

import schedule
import time

def Display():
    print("Jay Ganesh....")
    
schedule.every(2).seconds.do(Display)

while True:
    schedule.run_pending()
    time.sleep(1)