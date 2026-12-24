No = int(input("Enter a Number : "))

P = 0 

for i in range (1 , No + 1) : 
    if No % i == 0 :
        P = P + 1 

if P == 2 : 
    print("The given number is a Prime Number")

else : 
    print("The given Number is not a Prime Number")

