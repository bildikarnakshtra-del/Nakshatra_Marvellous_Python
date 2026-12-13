print("Enter your Age : ")
Age = int(input())

if ((Age >= 0) and (Age <= 10)) :
    print("Yayyyy!!! Free Ticket")
elif ((Age >= 11) and (Age <= 40)) :
    print("Your Ticket costs 1000 RS")
elif ((Age >= 41) and (Age <= 65)) :
    print("Your Ticket costs 700 RS")
else :
    print("Woahhoo!!! 500 RS")
