"""1.Solve then number question till it's reduce to single digit.
Example:
Input: n = 12345
Output: 6
Explanation = 1+2+3+4+5 = 15 -> 1+5 = 6"""

# In the assignment expression, we define variable 'number' and assign the value to it through input() function and convert into int datatype
number = int(input("Enter the number: "))

# Implemeting nested while loop
# First check whether the given number is greater than 10
while number>=10:
    total = 0
    # inner loop: check number is greater than 0, 
    while number > 0:
        total += number % 10
        number //= 10  # number = number // 10 (floor division) cutting off last digit at each iteration
    # when number  for ex: 1234 becomes 0, at this point total is 15. but still be want only single digit 
    # so, leading for second outer iteration i.e number = total and condition of outer loop: n>=10 => 15>=10 satisfies, loop re-runs
    number = total
# prints the output
print(number)   

# Using for loops
#  In the assignment expression, we define variable 'number' and assign the value to it through input() function and convert into int datatype
number = int(input("Enter the number: "))
# initializing nested for loops
for i in range(number):
    # if the entered number is a single digit, outerloop breaks and print() call function display the single digit output
    if number <10:
        break
    # defining variable 'total' initialize it with 0, which is acts like value holder for the computation untill assigns
    # its value to variable 'number'
    total = 0
    for i in range(number):
        # the value of number from the floor division below becomes 0, inner loop breaks
        if number == 0:
            break
        total += number % 10
        number //= 10
    # this below 'number' is a new variable, is rewritten and its value is assigned to it through value holder variable 'total'
    # 'total' will hold the last computation value
    # notice this assignment expression inside outer for-loop, but not inner for-loop, that means as soon as new variable
    # "number" is equal to a single digit number, the outer loop condition number<10 satifies, leads to breaking of outer for loop
    number = total
# coming out of loop, print() function prints the output.

print(number)

print("\n")


"""2.From the given number find the longest consecutive numbers
Example:
Input: n = 1122232
Output: 3
Explanation: longest consecutive number in the above number is 222 i.e., length is 3"""

# In the assignment expression, we define variable 'number' and assign the value to it through input() function and convert into int datatype
number = int(input("Enter the number: "))

# First, we extract the last digit from the number for comparision with other digits in the given number#
#Note: we going do comparision from right to left
last_digit = number%10

# we cut off the the last_digit from the rest of digits of number
number //= 10

# using assignment expression, we define variable "currentStreak" by default it is 1, as so far 
# we have seen only one count of a digit(same kind) i.e last_digit
currentStreak = 1

# we define variable "maximumStreak" i.e highest of counts  amoung every digit(same kind) thats repeated, this is by default also 1
maximumStreak = 1

while number > 0:
    # we extract next digit after the last_digit
    next_digit = number % 10 
    # again cutting off the last digit for further comparison
    number //= 10
    if next_digit == last_digit:
        # when last_digit equals to the digit just next to it, meaning they are same then currentStreak will increment
        currentStreak += 1
        # reassign the maximumStreak for updating streak to the highest record.
        maximumStreak = max(maximumStreak, currentStreak)
    else:
        # currentStreak is 1 when next_digit != last_digit, resulting streak that digit to remain at 1
        currentStreak = 1
    # rewritten the last_digit such that next_digit will become last_digit when comparision is moving right to left
    last_digit = next_digit


print(maximumStreak)

# using for loop:
number = int(input("Enter the number: "))
last_digit = number%10
number //= 10
currentStreak = 1
maximumStreak = 1
for i in range(number):
    if number == 0:
        break
    else:
        next_digit = number % 10
        number //= 10
        if next_digit == last_digit:
            currentStreak += 1
            maximumStreak = max(maximumStreak, currentStreak)
        else:
            currentStreak = 1
        last_digit = next_digit

print(maximumStreak)

print("\n")
    
"""3.reverse a negative digit:
Example:
Input: n=-123
Output: -321"""
# Using while loop.
number = int(input("Enter the number: "))

# defining variable 'sign' using inline condition statements 
sign = -1 if number <0 else 1 

# finding the absolute value of negative number will always become a positive number
number = abs(number)
# defining variable 'reverseNumber' which is acts as value holder of the computation, by default is 0
reverseNumber = 0
 
while number > 0:
    lastDigit = number %10
    reverseNumber = reverseNumber*10 + lastDigit
    number //= 10


print(reverseNumber * sign)

# Using for loop.
number = int(input("Enter the negative number: "))
sign = -1 if number <0 else 1
number = abs(number)
reverseNumber = 0
for i in range(number):
    if number == 0:
        break
    else:
        lastDigit = number % 10
        reverseNumber = reverseNumber * 10 + lastDigit
        number //= 10
print(reverseNumber * sign)

print("\n")

"""4.From the given number find the first repetitive number index
Example:
Input: n=251235
Output: 3
Explanation: the first number which is repeating is 2 at the index 3"""

# Using while loop

number = abs(int(input("Enter the number: "))) # number is converted in absolute value, considering negtive integers
number = str(number) # number is converted to string datatype for indexing feature.
# defining list datatype the holds already seen digits in the given number
# Note: By default assumption from left to right we are checking each digits in the number for repetive digit at the first notice
# so, we are considering none were seen at first glance more than single time. Otherwise this code breaks
listOfseenNumbers = []

# defining variable 'index' and giving to it default value 0 as to retrieve first Index
index = 0

resultIndex = -1 # denoting that no repetitive digits found at the first seen index (just for convention) 

while index < len(number):
    # extracting the first digit at zero index place in the number(string)
    currentDigit = number[index]
    # check if the extracted digit is already in the list, if yes output that index and break the loop
    if currentDigit in listOfseenNumbers:
        resultIndex = index
        break
    # if not move onto next index
    else:
        listOfseenNumbers.append(currentDigit)
        index += 1


print(resultIndex)

# Using for loop
number = abs(int(input("Enter the number: ")))
number = str(number)
listOfseenNumbers = []
resultIndex = -1
for index in range(len(number)):
    currentDigit = number[index]
    if currentDigit in listOfseenNumbers:
        resultIndex = index
        break
    else:
        listOfseenNumbers.append(currentDigit)
      
print(resultIndex)



