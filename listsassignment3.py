#1.Create and Print a List
numlist = [x for x in range(10,60,10)]
print(numlist)

#2.Print Fist and Last Element
numlist = [x for x in range(5,30,5)]
print(numlist)
First = numlist[0]
Last = numlist[-1]

length  = len(numlist)
for i in range(length):
    if i == 0:
        print("First", numlist[i])
    if i == length-1:
        print("Last", numlist[i])

#Q3 Find Length (without len())
numlist = [x for x in range(10,50,10)]
print(numlist)
length = 0
for i in range(len(numlist)):
    length += 1
print(length)

# Q4. Find Sum
numbers = [10, 20, 30, 40]
total = 0
for num in numbers:
        total += num
print(total)

# Q5. Find Largest

numbers = [15, 45, 20, 90, 30]
largest = numbers[0]
for num in numbers:
    if num > largest:
            largest = num
print(largest)

# Q6. Find Smallest
numbers = [15, 45, 20, 90, 30]
smallest = numbers[0]
for num in numbers:
    if num < smallest:
            smallest = num
print(smallest)

# Q7. Count Even Numbers

numbers = [2, 5, 8, 9, 10]
even_count = 0
for num in numbers:
    if num % 2 == 0:
        even_count += 1
print(even_count)

# Q8. Count Odd Numbers
numbers = [2, 5, 8, 9, 10]
odd_count = 0
for num in numbers:
    if num % 2 != 0:
        odd_count += 1
print(odd_count)

# Q9. Reverse List
numbers = [10, 20, 30, 40]
reversed_list = []
index = len(numbers) - 1   # only used to walk backwards, not as a shortcut
while index >= 0:
    reversed_list.append(numbers[index])
    index -= 1
print(reversed_list)

# Q10. Search Element
numbers = [10, 20, 30, 40]
target = 30
found = False
for num in numbers:
    if num == target:
        found = True
        break
    if found:
        print("Element Found")
    else:
        print("Element Not Found")

# Q11. Count Occurrences
numbers = [10, 20, 10, 30, 10]
target = 10
occurrences = 0
for num in numbers:
    if num == target:
        occurrences += 1
print(occurrences)

# Q12. Remove Element
numbers = [10, 20, 30, 40]
target = 30
result = []
for num in numbers:
    if num != target:
        result.append(num)
print(result)

# Q13. Insert Element
numbers = [10, 20, 40]
position = 2
element = 30
result = []
for index in range(len(numbers) + 1):
    if index == position:
        result.append(element)
    if index < len(numbers):
        result.append(numbers[index])
print(result)

# Q14. Copy List
numbers = [5, 10, 15]
copied_list = []
for num in numbers:
    copied_list.append(num)
    if copied_list == numbers and copied_list is not numbers:
        print("Copied Successfully")
    else:
        print("Copy Failed")

# Q15. Separate Positive & Negative Numbers
numbers = [-5, 10, -3, 20, -8, 15]
positive = []
negative = []
for num in numbers:
    if num >= 0:
        positive.append(num)
    else:
        negative.append(num)
print("Positive:", positive)
print("Negative:", negative)
