import schedule
import time

def task():
    print("Task executed!")

# Schedule the task every 10 seconds
schedule.every(10).seconds.do(task)

# You can also schedule by time
# schedule.every().day.at("14:30").do(task)

print("Scheduler started...")

while True:
    schedule.run_pending()
    time.sleep(1)