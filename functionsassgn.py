# Find sum of consecutive numbers. 3,5,7...
# def consecutive(x=1,y=100):
#     for i in range(x,y):
#         a = i
#         b= i+1
#         c = a+b
#         print(c,end=" ")
# consecutive()

# print("/n")

# # a sum of numbers
# def sum(*args):     # *args is multiple arguments passed as in tuple
#     sum = 0
#     for number in args:
#         sum += number
#     return sum 
# print(sum(10,20))

# print("/n")

# # average of numbers
# def average(*args):
#     count = 0
#     for i in args:
#         count +=1
#     sum = 0
#     for i in args:
#         sum += i
#     average = sum/count
#     return average
# print(average(10,20)) # 15.0

# print("/n")

# # maximum of give numbers
# def maximum(*args):
#     maximum = max(args)
#     return maximum
# # minimum of given numbers
# def minimum(*args):
#     minimum = min(args)
#     return minimum
# print(maximum(10,20,30)) # 30
# print(minimum(10,20,30)) # 10

# print("/n")

# # check whether a given number is a prime number:
# def prime(n):
#     for i in range(2, n):
#         if n%i==0:
#             return False
#         break
#     return True

# print(prime(3)) # True
# print(prime(4)) # False
# print("/n")
# # print all the prime number between the range

# def primeN(s,e):
#     while s<=e:
#         num = 2
#         is_prime = True
#         while num<s:
#             if s%num==0:
#                 is_prime= False
#                 break
#             num+=1
#         if is_prime:
#             print(s,end=" ")

#         s +=1
# primeN(100,200)
# print("/n")
# # or can be rewritten as considering optimization
# def primen(s,e):
#     while s<=e:
#         if s<2:
#             s+=1
#             continue
#         if s >2 and s%2 == 0:
#             s+=1
#             continue
#         is_prime= True
#         num = 2
#         while num*num<=s:
#             if s%num==0:
#                 is_prime = False
#                 break
#             num+=1
#         if is_prime:
#             print(s, end=" ")
#         s+=1

# primen(100,200)

def primeN(s,e):
    while s<=e:
        num = 2
        is_prime = True
        while num<s:
            if s%num==0:
                is_prime= False
                break
            num+=1
        if is_prime:
            print(s,end=" ")

        s +=1
# primeN(100,200)
numbers = [(1,10),(10,20),(20,30)]

for s, e in numbers:
    primeN(s,e)
    print("/n")
    print("-"*10)
    