import schedule
import datetime
import time

def Display():
    print("Jay Ganesh...")

def main():
    print("Inside task schedular :",datetime.datetime.now())

    schedule.every(5).seconds.do(Display) # dar 5 secound madhe run hoele

    # wait 
    

if __name__ == "__main__":
    main() 