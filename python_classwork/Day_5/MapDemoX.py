CheckEven = lambda No : (No % 2 == 0)

Increment = lambda No : No+1


def main():
    Data = [1, 2, 3, 4, 5, 6]
    
    print("Input data :", Data)
    
    FData = list( filter(CheckEven, Data) )         # typecast kel list - yenarya answer list format madhe de
    
    print("Data after filter : ", FData)
    
    MData = list(map(Increment, FData))            # map : saglyana - same operation
    
    print("Data after filter : ", MData)
    
if __name__ == "__main__":
    main()
    

# filter : given data la filter karun data det - it filter based on condtion

# map : used to apply same operation on all filter data

# reduce : combine output of map data and reduce into single result