#Create a function named :
#DisplayMessage(message)
#Schedule the function using:
#schedule.every(5).seconds.do(DisplayMessage,message)
import schedule
import time

# Function to display the message
def DisplayMessage(message):
    print(message)

def main():
    # Accept input from the user
    message = input("Enter the message: ")

    # Schedule the function every 5 seconds
    schedule.every(5).seconds.do(DisplayMessage, message)

    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__ == "__main__":
    main()