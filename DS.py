#LIST 
#syntax of list 

# l = [12,13,14,15,26,37,40]

# print(l)

#superpowers of list :

#Heterognous nature 
#a LIST can store any kind of data type at the same time 
#EG:
# a = [12,34.2,"hello",[1,2,3],True,(1,2,3),print("hello")]
# print(a)

#Ordered

# a=[10,20,30,40.50]
# print(a[0])
# print(a[0:3])

#Mutable
#you can change any value of list
# a = [10,20,3,40,50]

# a[2] = 30

# print(a)

#Duplicates 
#List can store duplicate items

# a=[12,12,12,12,12,12,12]

#List traversing

# a = [10,20,30,40,50]

#method 1 -> traversing over elements

# for i in a:
#     print(i)

#method 2 -> iterating over index 

# for i in range(5):# jab length nhi pata hota list ki tho 5 ki jagah len() likhenge
#     print(f"{i}->{a[i]}")

# a=[10,20,30,40]

# a.append(50)
# print(a)

# #count
# a=[10,20,30,40,10,10,20,20,20,10,10]

# print(a.count(10))

#extend 
# a=[10,20,30,40]

# a.extend("hello")
# print(a)

# a=[10,20,30,40]

# a.extend([1,2,3,4,5])

# print(a)

#insert

# a=[10,20,30,40]
# a.insert(1,20)

# print(a)

#remove
# a=[10,20,30,40]

# a.remove(30)

# print(a)

#reverse
# a=[10,20,30,400]

# a.reverse()
# print(a)


#sort
# a=[100,400,30,40]
# a.sort()
# # a.sort(reverse=True)
# print(a)

# #list problems:

# a=[10,89,12,45,23,90]
# b=[]
# for i in range(len(a)-1,-1,-1):
#     print(a[i])
#     b.append(a[i])

# print(b)


#palindromic list
# a=[10,20,30,40,30,20,10]
# b=[]
# for i in range(len(a)-1,-1,-1):
#     b.append(a[i])

# if a==b:
#     print("palindromic list")

# else:
#     print("not a  palindromic list")


#palindromic list (without using b=[])
a=[10,20,30,30,20,10]
v=len(a)-1
for i in range(0,len(a)//2):
    if a[i]==a[v] :
     v=v-1
    else:
       print("not a palindrome")
       break

else:
    print("palindrome")

#find the largest element in a list 

l=[12,23,13,45,12,78,15]
max=l[0]
index=0
for i in range(1,len(l)):
   if l[i]>max:
      index=i
      max=l[i]
print(f"your largest number is {max} at {index} index")

#sorting without using sort function:
l=[12,67,13,82,34,67,12,89]
for j in range(len(l)-1):
    for i in range(len(l)-1-j):
        if l[i]>l[i+1]:
            l[i],l[i+1]=l[i+1],l[i]
print(l)

        
