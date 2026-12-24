A = int(input("Enter a Number : "))

temp = A 
reverse = 0 

while A > 0 : 
    digits = A % 10 
    reverse = reverse * 10 + digits 
    A = A // 10 

if temp == reverse : 
    print("The given number is a Palindrome Number")

else : 
    print("The given number is not a Palindrome Number")

