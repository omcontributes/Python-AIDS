def Display(*No):            # *No mhnje kiti pn parameter / arguments chalel eg- 0 , 1, 5 ,100
    print(No)
    print(type(No))
    print(len(No))
    
def main():
    Display(11, 90.99, "Pune", True)

if __name__ == "__main__":
    main()
