# write a program which accept one number and check whether it is palindrome or not

def CheckPalindrome(No):
    
    Original = No
    Reverse = 0
    
    while(No != 0):
        digit = No % 10
        
        Reverse = (Reverse * 10) + digit
        
        No = No // 10
    
    if(Original == Reverse):
        return True
    else :
        return False
    
    
def main():
    Value = int(input("Enter number : "))
    
    Result = CheckPalindrome(Value)
    
    if(Result == True):
        print(Value , "is a palindrome ")
        
    else:
        print(Value , " is not a palindrome")
    
if __name__ == "__main__":
    main()