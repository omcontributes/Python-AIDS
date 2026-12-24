import MarvellousList 

def main():
    Data = []      # empty list created
    
    Size = int(input("Enter number of elements :"))
    
    print("Please enter the elements :")
    
    for i in range(Size):
        No = int(input())
        Data.append(No)         
        
    Answer = MarvellousList.Summation(Data)
    print("Summation is :", Answer)

if __name__ == "__main__":
    main()