# write a program which accept one number and display all even numbers till that number

def DisplayEven(No):
    for i in range(1, No+1):
        if(i % 2 == 0):
            print(i)
        
    
def main():
    Value = int(input("Enter number :"))
    DisplayEven(Value)
    
if __name__ == "__main__":
    main()