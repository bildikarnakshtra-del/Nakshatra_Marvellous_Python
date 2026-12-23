def Div (No) : 

    if (No % 3 == 0 ) and (No % 5 == 0) :
        return True 

    else : 
        return False 

def main () :

    print("Enter a Number : ")
    A = int(input())
    Ans = Div(A)

    if Ans == True : 
        print(A , "is Divisible by 3 and 5")

    else : 
        print(A , "is Not Divisible by 3 and 5")

if __name__ == "__main__" :
    main() 
