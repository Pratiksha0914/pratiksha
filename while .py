#sum of all the digits
# n= int(input("enter your number :-"))
# sum=0
# while n > 0:
    
#     sum=sum+(n%10)
#     n=n//10
# print(sum)

#print the number in reverse order
# n= int(input("enter your number:-"))
# rev=0
# while n>0:
#    rev = rev *10 + (n%10)
#    n= n//10
# print(rev)


#print the number in reverse order and check number is palindrome number or not:
n=int(input("enter the number:-"))
copy=n
rev=0
while n>0:
    rev=rev*10+(n%10)
    n=n//10

if n==rev:
    print("palindrome number")
else:
    print("not palindrome number")

# strong number 

# n=int(input("enter the number:-"))
# copy=n
# sum=0
# while n>0:
#    z=(n%10)
#    fac=1
#    for i in range(1,z+1):
#       fac=fac *i 
# sum=sum+fac 
# n=n//10 

# if copy == sum :
#    print("your number is strong")
# else:
#    print("not a strong number")

#find all the digits that are prime in a number:

# n=int(input("enter the number :-"))
# while n>0:
#     z=(n%10)
#     if z==3 or z==2 or z==5 or z==7:
#         print(z)
#     n=n//10

#find all the prime numbers in a range 1 to a:
# a=int(input("enter the number:-"))
# for j in range(2,a+1):
#     n = j

#     for i in range(2,n//2+1):
#         if n%i==0:
#             break
#         else:
#             print(n)

#print all strong number in a range(1 to n) :
a=int(input("enter your number:-"))
for j in range(1,a+1):
  n=j
copy=n
sum=0
while n>0:
    z= n%10
    fact=1
   
    for i in range(1,z+1):
       fact=fact *i 
    sum=sum+fact
    n=n//10 

if sum == copy :
      print(copy)
    

            




