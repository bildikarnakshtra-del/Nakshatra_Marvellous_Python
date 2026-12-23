def Cube (No) : 
    Result = 0 
    Result = No * No * No 
    return Result 

def main() :

    A = int(input("Enter a Number : "))
    Ans = Cube(A)
    print("The Cube of " , A , "is : " , Ans)

if __name__ == "__main__" :
    main ()
