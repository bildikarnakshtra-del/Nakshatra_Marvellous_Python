print("Enter a Number : ")

A = int(input())

Sum = 0 
while A > 0 :
    Add = A % 10 
    Sum = Sum + Add 
    A = A // 10 

print("The sum of all the digits of the given number is : " , Sum)
