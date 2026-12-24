def Summation(Values):
    Sum = 0
        
    for x in Values:
        Sum = Sum + x
        
    return Sum

def main():
    Data = []      # empty list created
    
    Size = int(input("Enter number of elements :"))
    
    print("Please enter the elements :")
    
    for i in range(Size):
        No = int(input())
        Data.append(No)         
        
    Answer = Summation(Data)
    print("Summation is :", Answer)

if __name__ == "__main__":
    main()