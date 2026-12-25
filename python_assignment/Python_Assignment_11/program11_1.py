# write a program which accept one number and check whether it is prime or not

def CheckPrime(No):
    for i in range(2, No):
        
        if(No % i == 0):
            return False
        
    return True
    
def main():
    
    Value = int(input("Enter number : "))
    
    Result = CheckPrime(Value)
    
    if(Result == True):
        print(Value ," is prime number ")
        
    else:
        print(Value ,"Number is not prime number ")
    
    
if __name__ == "__main__":
    main()
    