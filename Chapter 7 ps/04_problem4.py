#Write a program to find whether a given number is prime or not. 

n = int(input("Enter any number: "))
if (n<=1):
    print("The number is not prime")
else:

    for i in range(2, n , 1):
        if (n % i == 0):
            print("Not Prime")
            break  
    else:
        print("The Number is Prime")
        