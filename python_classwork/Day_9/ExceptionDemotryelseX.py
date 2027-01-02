def main():
    Ans = 0
    try:
        print("Enter 1st Number : ")
        No1 = int(input())

        print("Enter 2st Number : ")
        No2 = int(input())

        Ans = No1 / No2

    except ZeroDivisionError:
        print("Unable to divide by Zero")

    except ValueError:
        print("Unable to divide by with non integers")
        
    else:                                                                                                                                   
        print("division is : ",Ans)

    finally:
        print("Inside Finally block")

if __name__ == "__main__":
    main()