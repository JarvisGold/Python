#Write a program to find the sum of first n natural numbers using while loop.
n = int(input("Enter any number: "))
sum = 0
i = 0
while(i<=n):
    sum = sum + i
    i += 1

print(f"The sum of first {n} natural numbers is {sum}")