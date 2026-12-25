# write program which accepts one number and display its square

def Square(No):
    return No * No

def main():
    Value = int(input("Enter number : "))
    Result = Square(Value)
    print(Result)
    
if __name__ == "__main__":
    main()