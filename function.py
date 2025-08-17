# def Su():
#     print("football")

# print(Su())


#-----------------------to add tu variables-------------------

# def add(a, b):
#     return a + b

# print(add(5, 4))  


# def greet(name="Guest"):
#     print(f"Hello, {name}")         
# greet("Vivek")      


#-----------------this is to get si or we can use anything----------------------

# def si(P,R,T):
#     print((P*R*T) /100 )
# si(10000,2,2)

#------------------to get even no. odd no.-------------------------

# def even(a):
#     print(a%2==0)

# even(20)

# def odd(a):
#     print(a%2==1)

# odd(21)


#---------------in same function can get both even no. or odd no.-------------------

# def check_even_odd(num):
#     if num % 2 == 0:
#         return "Even"
#     else:
#         return "Odd"

# print(check_even_odd(10)) 


#------------------------------------to get factorial of a no.-------------------------------

# def factorial(n):
#     result = 1
#     for i in range(1, n+1):
#         result *= i
#     return result

# print(factorial(5)) 


#---------------------------------to get even odd by range-----------------------------------

# def even_odd(a):
#     print(a%2==0)
#     for i in range(a):
#         if i%2==0:
#             print(i,"even no.")
#         else:
#             print(i,"odd no.")

# print(even_odd(100))    


#-------------------------to find max no. in three digit or by adding more no. we can add more no.--------------------------

# def max_of_three(a, b, c):
#     return max(a, b, c)
# print(max_of_three(10, 20, 15))


#------------------------------palindrome checker in no. or word should see same if we turn them----------------------------------

# def is_palindrome(word):
#     return word == word[::-1]
# print(is_palindrome("madam"))
# print(is_palindrome("hello")) 


#------------------------------to find prime no.------------------------------

# def is_prime(n):
#     if n < 2:
#         return False
#     for i in range(2, int(n**0.5)+1):
#         if n % i == 0:
#             return False
#     return True
# print(is_prime(4))
# print(is_prime(25))


#------------------------function ke andar function------------------------

# def hm(name):
#     def sun():
#         print(f"good morning {name}")
#     sun()

# hm("jayant")


#------------------------function with more keywords and arguments-----------------------

# def my_function(child3, child2, child1):
#     print("The youngest child is " + child2)

# my_function(child1 = "Emil", child2 = "Tobias", child3 = "Linus")


# def fruits(f1,f2,f3):
#     print("i love to eat " + f1)
# fruits(f1="mango",f2="banana",f3="apple")


#-----------------------into-------------------------

# def add(a=8):
#     print(a*9)

# add()


#---------------------------passing list in argument------------------------

# def my_function(food):
#   for x in food:
#     print(x)

# fruits = ["apple", "banana", "cherry"]

# my_function(fruits)


#--------------------------------return-----------------------

# def my_function(x):
#   return 5 * x

# print(my_function(3))
# print(my_function(5))
# print(my_function(9))


#---------------------------Recursion-------------------------------

def tri_recursion(k):
  if(k > 0):
    result = k + tri_recursion(k - 1)
    print(result)
  else:
    result = 0
  return result

print("Recursion Example Results:")
tri_recursion(5)