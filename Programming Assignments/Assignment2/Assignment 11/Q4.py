A = int(input("Enter a Number : ")) 

reverse = 0 

while A > 0 : 
    digits = A % 10 
    reverse = reverse * 10 + digits 
    A = A // 10 

print("The reverse of the given number is : " , reverse)

