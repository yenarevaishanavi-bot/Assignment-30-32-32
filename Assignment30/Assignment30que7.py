# write a python program that performs a file backup every hour
#the proram should
#1.Acceptthe source file path
# 2. Accept the destination directory path
# 3. Copy the source file to the destination directory
# 4. Add the current date and time to the backup filename
# 5. Write the backup operation details info

#backup_log.txt
#example backup filename:
#Data_25/07/2026_16_30_00.txt
#Example log entry:
#Backup completed successfully at 25-07-2026 04:30:00 PM
#use the shutilmodule for file copying
import schedule
import time
import shutil
import os
import datetime

# Input फक्त एकदाच घ्या
Source = input("Enter source file path : ")
Destination = input("Enter destination directory : ")

def BackupFile():

    Current = datetime.datetime.now()

    TimeStamp = Current.strftime("%d-%m-%Y_%H_%M_%S")

    FileName = os.path.basename(Source)

    Name, Extension = os.path.splitext(FileName)

    BackupName = Name + "_" + TimeStamp + Extension

    DestinationPath = os.path.join(Destination, BackupName)

    shutil.copy(Source, DestinationPath)

    with open("backup_log.txt", "a") as Log:
        Log.write("Backup completed successfully at : ")
        Log.write(Current.strftime("%d-%m-%Y %I:%M:%S %p"))
        Log.write("\n")

    print("Backup completed successfully")

schedule.every(10).seconds.do(BackupFile)

while True:
    schedule.run_pending()
    time.sleep(1)