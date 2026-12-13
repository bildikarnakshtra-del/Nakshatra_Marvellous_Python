a = 10 
b = 10 

print(id(a) == id(b)) #Gives True because both a and b point to the same memory location as they are immutable objects. 

a = [10]
b = [10]

print(id(a) == id(b)) #Gives False because both a and b point to different memory locations as they are mutable objects.
