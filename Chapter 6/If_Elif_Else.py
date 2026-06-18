a = int(input("Enter Your Age: "))
if (a >= 18 and a <= 45):
    print("You are an Adult!")
elif(a>45 and a < 100 ):
    print("You are a Citizen!")
elif(a<0 or a>100):
    print("Age Cannot Be Negative!")
elif(a==0):
    print("You Entered 0 which is an Invalid Age!")
print("Here Ends The Program!")