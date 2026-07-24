#write a program that accepts:
#A message from the user
#A time interval in seconds
#Schedule the program to display the message repeatelly after the specified interval
import time

# Accept input from the user
message = input("Enter the message: ")
interval = int(input("Enter the time interval (in seconds): "))

print("Press Ctrl + C to stop the program.")

while True:
    print(message)
    time.sleep(interval)