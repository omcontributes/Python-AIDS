def CheckEven(No):
    return (No % 2 == 0)

def Increment(No):
    return No + 1


def main():
    Data = [1, 2, 3, 4, 5, 6]
    
    print("Input data :", Data)
    
    FData = list( filter(CheckEven, Data) )         # typecast kel list
    
    print("Data after filter : ", FData)
    
    MData = list(map(Increment, FData))            # map : saglyana - same operation
    
    print("Data after filter : ", MData)
    
if __name__ == "__main__":
    main()