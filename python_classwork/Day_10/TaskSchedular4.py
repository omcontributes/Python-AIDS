import schedule
import datetime
import time

def Display():
    print("Jay Ganesh...")

def main():
    print("Inside task schedular :",datetime.datetime.now())

    schedule.every(5).seconds.do(Display)    # dar 5 second madhe run hoele

    # wait 
    while True:
        schedule.run_pending()
        time.sleep(1)


if __name__ == "__main__":
    main() 