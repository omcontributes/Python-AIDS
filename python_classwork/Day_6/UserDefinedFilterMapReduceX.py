#using lambda function

CheckEven = lambda No : (No % 2 == 0)

Increment = lambda No : No+1

Addition = lambda A, B : A + B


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

# [3, 5, 7,9]
def reduceX(Task, Elements):                # return single value
    
    Ret = 0
    
    for no in Elements:
        Ret = Task(Ret, no)
        
    return Ret
        

def main():
    Data = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    
    print("Input data :", Data)
    
    FData = list(filterX(CheckEven, Data))       # filter(1st parameter - kay kam karaych , 2nd parameter -te kam kashvar karaych ahe)
                                                 #  2, 4, 6, 8 
    
    print("Data after filter :", FData)
    
    MData = list(mapX(Increment, FData))           # 3, 5, 7,9
    
    print("Data after map : ", MData)
    
    RData = reduceX(Addition, MData)       #addition word task madhe jail, MData elements madhe jail
    
    print("Data after reduce : ", RData)
    
if __name__ == "__main__":
    main()