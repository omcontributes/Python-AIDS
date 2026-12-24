def Display(*No):            # *No mhnje kiti pn parameter / arguments chalel eg- 0 , 1, 5 ,100
    print(No)
    print(type(No))
    print(len(No))
    
def main():
    Display(10, 20, 30, 40, 50)

if __name__ == "__main__":
    main()
