# a=132
# b=345
# c=879
# d=890
# a=int(input("enter the number:-"))
#  copy=a
# rev=0
# while a>0:
#     rev=rev*10+(a%10)
#     a=a//10

# if n==rev:
#     print("palindrome number")
# else:
#     print("not palindrome number")

#the problem is we cannot use this code for multiple variables
#it can be used for (a)


#solution to this problem is function and lets see the syntax

#inbuild fuctions.
#example-> 
# print()
# input()
# int()
# float()

#user defined functions
# def palindrome(a):#a is a parameter
#     copy = a 
#     rev = 0
#     while a > 0:
#             rev = rev * 10 + a % 10
#             a //= 10

#     if copy == rev:
#         print("palindrome number")
#     else:
#         print("not a palindrome")
# a = 121
# b = 258
# c = 652
# d = 252

# palindrome(a)  #a is argument
# palindrome(b)    
# palindrome(c)    
# palindrome(d)    

# parameters and arguments:
#you can have multiple arguments and parameters:
# def addition(a,b,c):
#      print(f"your three numbers sum is {a+b+c}")

# addition(12,12,12)

#types of arguments/parameter:
#1) positional arguments:

# def info(name,age,number,email):
#     print(f"your name is {name}")
#     print(f"your age is {age}")
#     print(f"your number is {number}")
#     print(f"your email is {email}")

#situation 1 -> you have to provide age before name

#you have default/keyword arguments:
# info(age=23,name= "akarsh",number=9039485999,email="prstiej")

#you cannot use any positional arguments after keyword
#arguments 

#situation 2 -> you dont have the number of one student

# def info(name,age,email,number= None,):
#     print(f"your name is {name}")
#     print(f"your age is {age}")
#     print(f"your number is {number}")
#     print(f"your email is {email}")

# info("harsh",23,"harsh@gmail.com",9039485999)

#after default parameters you cannot write normal parameters

#stack memory
# def hello1():
#     hello2()
#     print("hello1")

# def hello2():
#     hello3()
#     print("hello2")

# def hello3():
#     hello4()
#     print("hello3")

# def hello4():
#     print("hello4")

# hello1()

#return keyword:

#1st return keyword:
def hello():
    print("how are you")
    return "what is your name "
print(hello())


#2nd return keyword:
def hello():
    print("how are you")
    return "what is your name "

a=hello()
print(a)

#print numbers from 1 to 500:
#you cannot use for loop
#you cannot use while loop
#you cannot write print 500 times

# def numbers(n):
#     if n==501:
#         return None
#     print(n)
#     numbers(n+1)
    
# numbers(1)

#print numbers from 500 to 1:
def numbers(n):
    if n==501:
        return None
    numbers(n+1)
    print(n)
    
numbers(1)
