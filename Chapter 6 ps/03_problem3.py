#A spam comment is defined as a text containing following keywords: 
#“Make a lot of money”, “buy now”, “subscribe this”, “click this”. Write a program 
#to detect these spams. 
comment_1 = "Make a lot of money"
comment_2 = "buy now"
comment_3 = "subscribe this"
comment_4 = "click this"
your_comment = input("Enter Your Comment: ")
if ((comment_1 in your_comment) or (comment_2 in your_comment) or (comment_3 in your_comment)or (comment_4 in your_comment)):
    print("your Comment is a Spam")
else:
    print(" your Comment is not a spam")