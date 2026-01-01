import secrets
import string
length=int(input("Enter length of your password"))

if length<=0:
    print("Invalid Length")
else:
    l=[]
    for i in range(length):
        l.append(secrets.choice(string.ascii_letters + string.digits + string.punctuation))
        
    print("Your password generated is: ",end="")
    for i in l:
        print(i,end="")
