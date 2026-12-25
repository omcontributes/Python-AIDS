# write a program which accept one number and print count of digits in that number 

def CountDigits(No):
    
    Count = 0
    
    if(No == 0):
        return 1            # count is 1
    
    while(No != 0):
        Digits = No % 10
        
        Count = Count + 1
        
        No = No // 10
        
    return Count
        
     
def main():
    Value = int(input("Enter number : "))
    
    Result = CountDigits(Value)
    
    print("Total digits : ", Result)
    
    
if __name__ == "__main__":
    main()