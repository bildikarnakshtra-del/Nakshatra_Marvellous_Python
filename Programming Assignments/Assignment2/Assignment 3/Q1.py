def Multiply (No1 , No2) :
    Result = No1 * No2 
    return Result

def main ( ) : 

    Value1 = int(input("Enter First Number : "))
    Value2 = int(input("Enter Second Number : "))

    Ans = Multiply(Value1 , Value2)
    print("The Multiplication of two Numbers is : " , Ans)
    

if __name__ == "__main__" :
    main( ) 

