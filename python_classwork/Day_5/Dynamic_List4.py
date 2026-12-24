def Summation(Values):
    Sum = 0
        
    for x in Values:
        Sum = Sum + x
        
    print("Summation is :", Sum)

def main():
    Data = []      # empty list created
    
    Size = int(input("Enter number of elements :"))
    
    print("Please enter the elements :")
    
    for i in range(Size):
        No = int(input())
        Data.append(No)         
        
    Summation(Data)

if __name__ == "__main__":
    main()