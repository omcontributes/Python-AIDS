from functools import reduce

CheckEven = lambda No : (No % 2 == 0)

Increment = lambda No : No + 1

Addition = lambda A, B : A + B


def main():
    Data = [1, 2, 3, 4, 5, 6]
    
    print("Input data :", Data)
    
    FData = list( filter(CheckEven, Data) )         # typecast kel list
    
    print("Data after filter : ", FData)
    
    MData = list(map(Increment, FData))            # map : saglyana - same operation
    
    print("Data after filter : ", MData)
    
    RData = reduce(Addition, MData)           # reduce is imported from module functools
    
    print("Data after reduce : ", RData)
    
if __name__ == "__main__":
    main()