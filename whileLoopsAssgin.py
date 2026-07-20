#Q1. Print using while loop from 1 to n numbers
n = int(input("Enter the number: "))
i = 1
while i<=n:
    print(i)
    i +=1

#Q2. Print all even numbers from 1 to n numbers
n = int(input("Enter the number: "))
i = 1
while i<=n:
    if i % 2 == 0:
        print(i)
    i += 1

#Q3. Print all odd numbers from 1 to n numbers
n = int(input("Enter the number: "))
i = 1
while i<=n:
    if i % 2 != 0:
        print(i)
    i += 1

#Q4. Print sum of n natural numbers
n = int(input("Enter the n natural numbers: "))
total = 0
i = 1
while i<=n:
    total += i
    i += 1
print(total)

#Q5. Reverse a number using a while looo
n = int(input("Enter the numbers: "))
tempN = n
reverseN = 0
while tempN>0:
    lastDigit = tempN % 10
    reverseN = reverseN * 10 + lastDigit
    tempN //= 10
print(reverseN)

#Q6. Count the number of digits in a number using while.
n = int(input("Enter the numbers: "))
tempN = n
count = 0
while tempN>0:
    tempN //= 10
    count += 1
print(count)

#Q7. Check if a number is a palindrome using while loop
n = int(input("Enter the numbers: "))
orgininalN = n
reversedN = 0
while n >0:
    lastDigit = n % 10
    reversedN = reversedN *10 + lastDigit
    n //= 10
print(reversedN == orgininalN)

#Q8. Print the Fibonacci sequence up to n terms using while loop
a,b = 0,1
n = int(input("Enter the number of numbers in the series: "))
count = 0
while True:
    if count > n:
        break
    print(a, end=" ")
    c = a+b
    count += 1
    a,b = b,c

#Q9. Print the nth Fibonacci number
n = int(input("Enter the number of numbers in the series: "))
count = 0
a,b = 0,1
c = 0
while True:
    if c == n:
        break
    if count == n:
        break
    c = a + b
    a,b = c,a
    count += 1
print(f"F({n}) = {c}")

#Q10. Find the factorial of a number using while loop
n = int(input("Enter the factorial of a number: "))
factorial = 1
while n>0:
    factorial *= n
    n -= 1
print(factorial)

#Q11. Given a non-negative integer n, compute the sum of the decimal digits
# using numeric operations using while loop
n = int(input("Enter the number to compute its sum of digits: "))
sumOfDigits = 0
while n>0:
    lastDigit = n%10
    sumOfDigits += lastDigit
    n //= 10
print(sumOfDigits)
    
#Q12.Given a positive integer n, count how many positive integers divide n exactly
#(i.e., number of divisors) using loops and numeric checks.
n = int(input("Enter the number: "))
i = 1
count = 0
while n>=i:
    if n%i==0:
        count +=1
    i+=1
print(count)

#Q13. Given positive integers N and k, compute the sum of all positive multiples of k that are<=N 
# using while loops and arithmetic only
N = int(input("Enter the number of multiples: "))
k = int(input("Enter the number for positive multiples: "))
i = 1
count = 0
total = 0
while True:
    if count == N:
        break
    total += k * i
    i += 1
    count += 1
print(total)

#Q14.Solve then number question till it's reduce to single digit
number = int(input("Enter the number: "))
while number>=10:
    total = 0
    while number > 0:
        total += number % 10
        number //= 10 
    number = total
print(total)

#Q15. From the given number find the longest consecutive numbers
number = int(input("Enter the number: "))
last_digit = number%10
number //= 10
currentStreak = 1
maximumStreak = 1
while number > 0:
    next_digit = number % 10 
    number //= 10
    if next_digit == last_digit:
        currentStreak += 1
        maximumStreak = max(maximumStreak, currentStreak)
    else:
        currentStreak = 1
    last_digit = next_digit
print(maximumStreak)

# Q16. print even and odd multiples of a give number in a table
N = int(input("Enter the number of multiples: "))
k = int(input("Enter the number of table: "))
count = 0
total = 0
i = 1
while N>=count:
    total = k * i
    count += 1
    if total%2==0:
        print(f"{k}*{i} = {total}")
    i+=1
N = int(input("Enter the number of multiples: "))
k = int(input("Enter the number of table: "))
count = 0
total = 0
i = 1
while N>=count:
    total = k * i
    count += 1
    if total%2!=0:
        print(f"{k}*{i} = {total}")
    i+=1

#Q17. Check whether a number is prime using a while loop:
n = int(input("Enter the number: "))
i = 1
count = 0
is_prime = True
while n>=count:
    if n%i==0 and i!=1 and i!=n:
        is_prime = False
    i+=1
    count+=1
#Q19. Print all the prime numbers between 1 to N
n = int(input("Enter the number: "))
num = 2
while num<n:
    is_prime = True
    i = 2
    while i*i<=num:
        if num %i == 0:
            is_prime = False
            break
    if is_prime:
        print(num)
    num += 1

#Q20.Product of Digits
n = int(input("Enter the number: "))
total = 1
while n>0:
    lastDigit = n%10
    total *= lastDigit
    n //= 10
print(total)

#Q21. Smallest Digit
n = int(input("Enter the number: "))
smallest = 9
while n>0:
    digit = n%10
    if digit < smallest:
        smallest = digit
    n //= 10
print(smallest)

#Q22. Largest Digit
n = int(input("Enter the number: "))
largest = 0
while n>0:
    digit = n%10
    if digit>largest:
        largest = digit
    n //= 10
print(largest)

#Q23. Find Armstrong Number
# 153 = 1**3 + 5**3 + 3**3 = 153
# 9474 = 9**4 + 4**4 + 7**4 + 4**4
n = int(input("Enter the number: "))
tempN = n
digits = 0

# First counting no. of digits
while tempN>0:
    digits += 1
    tempN //= 10

tempN = n
total = 0
# Now calculating sum of Armstrong
while tempN>0:
    digit = tempN%10
    total = total + (digit**digits)
    tempN //= 10
# checking for Armstrong
print(total==n)

#Q24 Count Even Digits
n = int(input("Enter the number: "))
count = 0
while n>0:
    lastDigit = n%10
    if lastDigit %2 == 0:
        count += 1
    n  //= 10
print(f" Even digits: {count}")

#Q25 Count ODD Digits
n = int(input("Enter the number: "))
count = 0
while n>0:
    lastDigit = n%10
    if lastDigit %2 != 0:
        count += 1
    n //= 10
print(f" Odd digits: {count}")

#Q26 Find GCD of two numbers
print("number1 should greater than number2")
number1 = int(input("Enter first number: "))
number2 = int(input("Enter second number: "))
while number2 !=0:
    remainder = number1 % number2
    number1 = number2
    number2 = remainder
print(f" GCD = {number1}")

