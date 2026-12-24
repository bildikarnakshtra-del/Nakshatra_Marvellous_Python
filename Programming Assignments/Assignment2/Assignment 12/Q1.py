A = str(input("Enter a character : "))

if len(A) != 1 :
    print("Invalid input. Please enter a single character / letter")

elif A in ('a', 'e', 'i', 'o', 'u', 'A', 'E', 'I', 'O', 'U') :
    print("Vowel")

else : 
    print("Not a vowel")
