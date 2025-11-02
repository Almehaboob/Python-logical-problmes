# a=input('enter ')
# b=a[::-1]
# if a==b:{
#     print('palndrm')
# }
# else:{
#     print('oops')


# Example array
# my_array = list('hello')

# # Initialize a counter
# count = 0

# # Iterate through the array and increment the counter for each element
# for item in my_array:
#     count += 1

# print("Number of items in the array:", count)  # Output: 5




# paragraph = "This is an example paragraph to count the occurrences of a  specific letter."
# count = paragraph.count('b')
# print(f"The letter 'b' appears {count} times in the paragraph.")
# paragraph = "This is an example paragraph to count the occurrences of a specific letter."
# letter = 'a'  # The alphabet you want to count
# count = 0

# # Loop through each character in the paragraph
# for char in paragraph:
#     # Check if the character matches the specified letter
#     if char == letter:
#         count += 1

# print(f"The letter '{letter}' appears {count} times in the paragraph.")




# a='hellow world '
# print(a)


# a=5
# b=5
# print(a+b)


# a=5
# b=10
# c=15
# s=(a+b+c)/2
# area=(s *(s-a)*(s-b)+(s-c))**0.5
# print (area)


# x=5
# y=10
# temp=x
# x=y
# y=temp

# print(x)
# print(y)




# import random

# print(random.randint(0,9))


# num =float (input('enter a number:'))
# if num>0:
#     print ('positive number')
# elif num==0:
#     print('zero')
    
# else:
#     print('Negative number')




# num=int(input('enter number:'))
# if(num%2)==0:
#     print(num,"is Even")
# else:
#     print(num, "is odd")



# a=int(input("enter 1st number"))
# b=int(input("enter 2nd number"))
# c=int(input("enter 3rd number"))
# if(a>b and a>c):
#     print (a,"is larger")
# elif(b>a and b>c):
#     print(b,"is larger")
# else:
#     print(c,"is larger")



# Program to check if a number is prime or not

num = int(input("enter  a number "))

# To take input from the user
#num = int(input("Enter a number: "))

# define a flag variable
# flag = False

# if num == 0 or num == 1:
#     print(num, "is not a prime number")
# elif num > 1:
#     # check for factors
#     for i in range(2, num):
#         if (num % i) == 0:
#             # if factor is found, set flag to True
#             flag = True
#             # break out of loop
#             break

#     # check if flag is True
#     if flag:
#         print(num, "is not a prime number")
#     else:
#         print(num, "is a prime number")