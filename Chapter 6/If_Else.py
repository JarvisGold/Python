a = int(input("Enter Year: "))
if ((a%4 == 0 and a%100!= 0) or (a % 400 == 0)):
    print(a,"Is a Leap Year")
else:
    print(a,"Is not a Leap Year")
