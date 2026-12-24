def main():
    Data = []      # empty list created
    
    Size = int(input("Enter number of elements :"))
    
    print("Please enter the elements :")
    
    for i in range(Size):
        No = int(input())
        Data.append(No)         # data navachya list madhe append kr No navacha variable
        
    print("User enterd data : ", Data)

if __name__ == "__main__":
    main()