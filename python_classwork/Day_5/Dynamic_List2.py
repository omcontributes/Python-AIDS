def Summation(Values):
    print("Values from summation function : ", Values)


def main():
    Data = []      # empty list created
    
    Size = int(input("Enter number of elements :"))
    
    print("Please enter the elements :")
    
    for i in range(Size):
        No = int(input())
        Data.append(No)         
        
    Summation(Data)        # we are passing list of values

if __name__ == "__main__":
    main()