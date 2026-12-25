import threading

def Demo():
     print("Inside demo: ", threading.get_ident())
        

def main():
    print("Inside main: ", threading.get_ident())      # get identity
    
    Demo()
    
if __name__ == "__main__":
    main()