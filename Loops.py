"""1.Given a non-negative integer n, compute the sum of the decimal digits
using numeric operations and loops only.
Example:
Input n: 4729
Output: 22"""
# Using numeric operations and Using loops:
# First there are the assignment expression, the variable 'n' its value is assigned through input() function and
# defining the variable 'sumOfDigits' and initializing it to 0
n = input("Enter the number to compute its sum of digits: ")
sumOfDigits = 0
# we loop through each character in the n which of string datatype 
for number in n:
	# we convert that each character back to an integer because we can't perform mathematical operations on strings
	number_int = int(number)
	# at start sumOfDigits is 0, and we add each digit to sumOfDigits in each iteration of the loop.
	sumOfDigits += number_int

# we call the print function to display the sum of digits of the number n.
print(f"The sum of digits of {n} is:")
print(sumOfDigits)

# we call the print function to display a new line for better readability of the output.
print("\n")

"""2.Given a positive integer n, count how many positive integers divide n exactly
(i.e., number of divisors) using loops and numeric checks.
Example:
Input n: 36
Output: 9"""

# we do the assignement expression to define the variable n and assign it the value through input() function
# we need to do numeric checks that means we going to use the modulus operator to check if n is divisible by each number from 1 to n.
n = int(input("Enter the to be divisible: "))

# Also we do the assignment expression to define the variable count and initialize it to 0, 
# which will be used to keep track of the number of divisors of n.
count = 0

# we define the generator expression (i.e range) to loop through each number from 1 to n+1 including n
for number in range(1, n+1):
	# we check if n is divisible by the number using the modulus operator. If n is divisible by the number, we increment the count variable by 1.
    if n%number == 0:
        count += 1

# we call the print function to display the number of divisors of n.
print(f"The total count of positive integers that can divide {n} is:")
print(count)

print("\n")

"""3.Determine whether a non-negative integer n is a palindrome in decimal form
using only numeric operations and loops.(no string conversions.)
    Note: palindrome means reversing the given number is also the same as 
    the given number.
    Example:
    Input n: 1221
    Output: True"""

# only through numeric operations and using for loops
n = int(input("Enter the number to check for palindrome(max digits: 10): "))
# As we restricted using string conversion, we need to find the count of digits in the number n,
# to know how many times we need to loop through the number n to reverse it, we assume parameter 
# in the range function to be 10 as reasonable assumption.
original_n = n # orginal form of the given number
reverse_n = 0 # reverse form of the number, at start initialize as 0
for i in range(10):
     # when first value of n = 0, we break the loop, making sure as it is not necessary to check number is a palindrome
     if n == 0:
          break
     else:
          # in this assignment expresssion we perform calculation to form digits of the n in the reverse order upon each iteration
          # first iteration: r_n = 0*10 + 1 = 1 = last_digit
          # second iteration: r_n = 1*10 + 2 = 12 = reverse of last two digits
          # third iteration: r_n = 12*10 + 2 = 122 = reverse of last three digits
          # fourth iteration: r_n = 122*10 +1 = 1221 = reverse of last four digits
          reverse_n = reverse_n * 10 + n % 10
          # just be before end of each iteration we cut off last digit of the number n
          n //= 10
print("Is the given number is palindrome?")
print(reverse_n == original_n)

print("Using while loop:")
# we can also do this using while loops
n = int(input("Enter the number to check for palindrome: "))
original_n = n
reverse_n = 0

# As along as n is greater than 0, while loop operates, but as soon as n = 0, while loop breaks, we come out of loop
while n>0:
     reverse_n = reverse_n*10 + n%10
     n //= 10
print("Is the given number is palindrome")
print(reverse_n==original_n)
print("\n")

"""4.Compute the Fibonacci number(0-indexed:F(0)=0, F(1)=1 using an iterative loop and numeric varialble only
[Indexed: 0,1]
Fibonacci : sum of previous two numbers is the current numbers: 0,1,1,2,3,5,8,13,21,55
Example:
Input: n=10
Output: 55"""
# using multiple variable assignment 
a,b =0,1

# asking the user for valid input for variable assignment n which total number of positive integers in the fibonacci series 
n = int(input("Enter the total number of numbers in the fibonacci series: "))
if n<0:
     print("Enter a non-negative  integer")
else:
    c =0 # defining c as default value, so F(0)= 0
    for i in range(n):
    # calculating sum last two numbers in the series upon each iteration
        c = a+b
     # using muliple variable assignment, reassigning the variable value for making sure only last two numbers in each iteration are added
        a,b = c,a
    print(f'The {n}th fibonacci number is:')
    print(c)

 

"""5.Given positive integers N and k, compute the sum of all positive multiples of k that are<=N 
using loops and arithmetic only.
Example:
Input: N = 20, k=3
Output: 63"""
N = int(input("Enter the end number till which for addition of positive multiples: "))
k = int(input("Enter the number for positive multiples: "))
total = 0
for i in range(1,N+1):
     total += k*i
print(f"The sum of all positive multiples of {k}, multiples which are <={N} is:")
print(total)
     