def CheckEven(No):
    return (No % 2 == 0)

def Increment(No):
    return No+1

def filterX(Task, Elements):                        # own userdefined filter
    Result = []          # empty list created
    
    for no in Elements:
        Ret = Task(no)
        
        if(Ret == True):
            Result.append(no)
    
    return Result

def mapX(Task, Elements):
    Result = []             # empty list created
    
    for no in Elements:
        Ret = Task(no)          # task jail increment la
        
        Result.append(Ret)
        
    return Result

def main():
    Data = [1, 2, 3, 4, 5, 6]
    
    print("Input data :", Data)
    
    FData = list(filterX(CheckEven, Data))       # filter(1st parameter - kay kam karaych , 2nd parameter -te kam kashvar karaych ahe)
    
    print("Data after filter :", FData)
    
    MData = list(mapX(Increment, FData))
    
    print("Data after map : ", MData)
    
if __name__ == "__main__":
    main()