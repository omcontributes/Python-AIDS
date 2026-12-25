# write program which accepts one number and print all odd numbers till that number

def DisplayOdd(No):
    
    for i in range(1 , No+1):
        if(i % 2 == 1):
            print(i)
    
def main():
    Value = int(input("Enter number : "))
    DisplayOdd(Value)
    
    
if __name__ == "__main__":
    main()
    

