# write a program which accepts one number and display multiplication table of that number

def Table(No):
    for i in range(1, 11):
        print(No * i)
        
def main():
    Value = int(input("Enter number:"))
    Table(Value)
    
if __name__ == "__main__":
    main()