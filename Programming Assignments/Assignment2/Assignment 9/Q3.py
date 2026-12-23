def Sq (A) : 
    Result = 0 
    Result = A * A
    return Result 

def main() :
    print("Enter a Number : ")
    A = int(input())

    Ans = Sq(A)
    print("The Square of " , A , "is : " , Ans)

if __name__ == "__main__" :
    main()
