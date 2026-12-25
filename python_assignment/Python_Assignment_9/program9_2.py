# program which contain one function CheckGreater() and accepts two numbers and print greater number

def CheckGreater(No1, No2):
    if(No1 > No2):
        print(" greater number is ", No1)
    else:
        print("greater number is ", No2)
    
def main():
    Value1 = int(input("Enter first number :"))
    Value2 = int(input("Enter second number :"))
    
    CheckGreater(Value1, Value2)

if __name__ == "__main__":
    main()