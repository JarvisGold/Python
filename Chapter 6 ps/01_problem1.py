#Write a program to find the greatest of four numbers entered by the user. 
a = int(input("Enter any Number: "))
b = int(input("Enter any Number: "))
c = int(input("Enter any Number: "))
d = int(input("Enter any Number: "))

if ( a>b and a>c and a>d):
    print(a,"is the greatest.")
elif ( b>a and b>c and b>d):
    print(b,"is the greatest.")
elif ( c>a and c>b and c>d):
    print(c,"is the greatest.")
elif ( d>a and d>b and d>c):
    print(d,"is the greatest.")
