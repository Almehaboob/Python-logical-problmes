# def factorial(n):
#     if n == 0 or n == 1:
#         return 1
#     return n * factorial(n - 1)

# # Test
# print(factorial(5))  # Output: 120




# n=int (input('enter a number '))

# def fact(n):
#     if n==0 or n==1:
#         return(1)
#     else:
#         return (n*fact(n-1))
# print (fact(n))


# def factorial(n):
#     if n==1 or n==0:
#         return 1
#     else:
#         return n*factorial(n-1)
# print (factorial(10))




# def fibonacci(n):
#     if n<=1:
#         return n
#     return fibonacci(n-1) + fibonacci(n-2)
# print (fibonacci(6))


# n=int (input('enter a number '))
# def fib(n):
#     if n<=1:
#         return n
#     return fib(n-1)+fib(n-2)
# print(fib(n))


# a=[1,2,3,4,5,6,7]
# def find_large(a):
#     larg=a[0]
#     for num in a:
#         if num>larg:
#             larg=num
#     return larg
# print(find_large(a))
    
    
    
# def factorial(x):
#     if x == 1:
#         return 1
#     else:
#         return (x * factorial(x-1))
# num = 3
# print("The factorial of", num, "is", factorial(num))



# x=lambda a:a+5
# print(x(5))


# class students:
#     def __init__(self,name ,age ):
#         self.name=name
#         self.age=age
#     def info(self):
#         print(self.age,self.name)
        
# stud=students('allu','15')       
 
# stud.info()



# def reverse(s): 
#   str = "" 
#   for i in s: 
#     str = i + str
#   return str
  
# s = "ALLU"
  
# print ("The original string  is : ",s) 
# print ("The reversed string(using loops) is : ",reverse(s)) 


# orginal=[1,2,3,4,5,4,3,2,3,4,5,2,6,7,7,]

# print(str(orginal))

# result=[]
# for x in orginal:
#     if x not in result:
#         result.append(x)
# print(str(result))