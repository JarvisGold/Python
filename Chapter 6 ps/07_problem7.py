#Write a program to find out whether a given post is talking about “Harry” or not. 
post = input("Enter Your Post: ")
check = "Harry"
if (check.upper() in post.upper()):
    print("The post is talking about Harry")
else:
    print("The post is not talking about Harry")