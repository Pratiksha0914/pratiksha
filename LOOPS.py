#control flow statements-LOOPS

# two types of loops
#1) FOR LOOP
#2) WHILE LOOP

#FOR LOOP

# a=range(1,10)

# for var in a:
#     print("harsh")

# for i in range(1,1001):
#     print("harsh")

# for i in range(20,71):
#     print(i)

# for i in range(-20,21):
#     print(i)

# for i in range(80,-51,-1):
#     print(i)

#print the table of 5

# for i in range(5,51,5):
#     print(i)

# a=int(input("tell your number:-"))

# for i in range(a,a*10+1,a):
#     print(i)

# n= int(input("enter the number:-"))

# for i in range(n):
#     print("hello world")

# n=int(input("enter the number:-"))
# for i in range(1,n+1):
#     print(i)


# n=int(input("enter the number:-"))

# for i in range(n,0,-1):
#     print(i)


# n= int(input("enter the number:-"))

# for i in range(1,11):
#     print(f"{n} x {i} = {n*i}")

# sum=0
# for i in range(1,n+1):
#     sum=sum+i

# print()


# n=int(input("enter the number:-"))
# factorial=1

# for i in range(1,n+1):
#     factorial=factorial *i

# print(f"your factorial till{n}is {factorial}")

# n=int(input("enter the number:-"))
# odd_sum=0
# even_sum=0

# for i in range(1,n+1):
#     if i % 2==0:
#         even_sum = even_sum + i
    
#     else:
#        odd_sum = odd_sum +i

#     print(f"""your even sum is{even_sum}and your odd sum is {odd_sum}""")

# n=int(input("enter the number:-"))

# for i in range(1,n+1):
#     if i % 3 ==0 or i % 5 ==0:
#         print(i)


# n=int(input("enter the number:-"))
# sum=0
# for i in range(1,n//2+1):
#     if n%i==0:
#         sum=sum+i
# print(sum)



# n=int(input("enter the number:-"))
# sum_of_odd_numbers =0
# for i in range(1,n+1):
#     if i% 2==0:
#       sum_of_odd_numbers=  sum_of_odd_numbers + i
#       print(sum_of_odd_numbers)

# n=int(input("enter the number:-"))
# sum=0
# for i in range(1,n//2+1):
#     if n%i==0:
#         sum=sum+i
# if sum==n:
#    print("perfect number")

# else:
#    print("not perfect")

#break,continue,else

#prime number question

#approach 1

# n=int(input("tell your number:-"))
# count =0
# for i in range (1,n+1):
#     if n%1==0:
#         count =count+1

# if count==2:
#     print("prime number")
# else:
#     print("composite number")

#approach 2
# n=int(input("enter the number:-"))

# for i in range(2,n//2+1):
#     if n%i==0:
#         print("your number is composite")
#         break
# else:
#     print("your number is prime")


#HCF of 2 numbers

# a= int(input("please tell your first number:-"))
# b= int(input("please tell your second number:-"))
# if a>b:
#     for i in range (b,0,-1):
#         if a%1 ==0 and b%i==0:
#             print(f"HCF is{i}")
#             break

# else:
#     for i in range(a,0,-1):
#         if a%i==0 and b%i==0:
#             print(f"HCF is {i}")
#             break
    
#LCM of 2 numbers

# a= int(input("please tell your first number:-"))
# b=int (input("please tell your second number:-"))

# if a>b:
#     for i in range(1,b+1):
#         if a*i%b ==0:
#             print(f"LCM is {a*i}")
#             break

# else:
#     for i in range(1,b+1):
#         if b*i % a==0:
#             print(f"LCM is {b*i}")
#             break

# a= int(input("enter the  first number:-"))
# b=int(input("enter the second number :-"))
# hcf=1 #assume
# for i in range(1,a+1):
#     if a%i==0 and b%i==0:
#         hcf=i

# # print(hcf)

# a=int(input("enter the  number:-" ))
# square=1

# for i in range(1,a+1):
#         square=i*i
        
# print(square)

# n="1028"
# sum = 0
# for i in str(n):
#     sum=sum+ int(i)

# print(i)

# num=153
# power= len(str(num))
# sum=0
# for i in str(num):
#     sum += int(i) **power

# if num ==sum:
#     print(f"{num}is an armstrong number.")

# else:
#     print(f"{num} is not an armsstrong number.")

# num=1221
# rev=str(num)[::-1]
# if int(rev)==num:
#     print("pallindrome")

# else:
#     print("not a pallindrome")





