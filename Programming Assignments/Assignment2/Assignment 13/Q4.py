A = int(input("Enter a number : "))

binary = bin(A)[2:] #starts from 2 to remove the '0b' prefix that Python adds to binary representations
print(binary)
