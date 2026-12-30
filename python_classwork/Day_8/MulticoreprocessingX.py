# multicoreprocessing

import multiprocessing
import time
import os


def SumCube(No):
    Sum = 0
    
    print("PID is : ", os.getpid())
    
    for i in range(1, No+1):
        Sum = Sum + (i**3)
        
    return Sum
        


def main():
    
    print("PID of main process is : ", os.getpid())
    
    start_time = time.perf_counter()
    
    Data = [10000000, 20000000, 30000000, 40000000]
    
    Result = []
    
    pobj = multiprocessing.Pool()
    
    Result = pobj.map(SumCube, Data)        # kay karaych ahe, kashavar karaych ahe
    
    pobj.close()
    
    pobj.join()   # saglya process end hot nahi toprayant thmb
    
    end_time = time.perf_counter()
    
    print(Result)
    
    print(f"Time required {end_time - start_time:.4f}")
    
if __name__ == "__main__":
    main()
