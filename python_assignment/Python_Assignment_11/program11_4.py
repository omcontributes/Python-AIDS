# write a program which accept one number and print reverse of that number 

def ReverseNo(No):
    
    if(No == 0):
        print(0)
        
    while(No != 0):
        Digit = No % 10
        print(Digit)
        
        No = No // 10
    
    
def main():
    Value = int(input("Enter number : "))
    
    ReverseNo(Value)
    
if __name__ == "__main__":
    main()