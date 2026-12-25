# write program for accepting one number form user and display its cube

def Cube(No):
    return No * No * No

def main():
    Value = int(input("enter number : "))
    Result = Cube(Value)
    print("Cube is : ", Result)

if __name__ == "__main__":
    main()