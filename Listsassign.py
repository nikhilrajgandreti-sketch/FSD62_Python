from random import randint
# importing 'randint' function from 'random' module for generation of list of random numbers
n = int(input("Enter the no. of elements in a list: "))
# creating a empty list later appended with random values
numlist = []
# Initializing for loop, to append a single random number upon each iteration
for i in range(n):
    num = randint(1,100)
    numlist.append(num)
print(numlist)
# max builtin funciton of the list can give highest value in the list
maximumNumber = max(numlist)
print(maximumNumber)
# min builtin function of the list can give lowest value in the list
minimumNumber = min(numlist)
print(minimumNumber)

# sum of elements in a list
sumAll = 0
# A list is an iterable, so upon each iteration i equals to each element in the list
for i in numlist:
    sumAll += i
print(sumAll)

# sum of even elements in a list
sumEven = 0
for i in numlist:
    if i%2==0:
        sumEven += i
print(sumEven)

# sum of odd elements in a list
sumOdd = 0
for i in numlist:
    if i%2 != 0:
        sumOdd += i
print(sumOdd)

# sum of elements in the list between a given range inclusive
startNum = int(input("Enter the starting number: "))
endNum = int(input("Enter the end number: "))
sumRange = 0
for i in numlist:
    if startNum<=i<=endNum:
        sumRange += i
print(sumRange)

# sum of elements which are prime numbers in the list
sumPrime = 0
print(numlist)
for i in numlist:
    isPrime = True
    for j in range(2,i):
        if i%j==0:
            isPrime = False
            break
    if isPrime:
        sumPrime += i
print(sumPrime)

# keep only prime numbers in the list
primeList = []
for i in numlist:
    isPrime = True
    for j in range(2,i):
        if i%j==0:
            isPrime = False
            break
    if isPrime:
        primeList.append(i)
print(primeList)