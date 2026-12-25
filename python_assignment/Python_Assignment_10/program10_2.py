# write a program to accept one number and print sum of N natural number.

def SumOfNo(No):
    Sum = 0
    
    for i in range(1, No+1):
        Sum = Sum + i
        
    return Sum
    
def main():
    Value = int(input("Enter number : "))
    
    Result = SumOfNo(Value)
    print(Result)
    
if __name__ == "__main__":
    main()
    
