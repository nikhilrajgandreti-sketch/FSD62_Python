"""Python LIsts - Medium Level coding Questions"""
"""Q1. Find the second largest elements
Input: 
Enter number of elements: 6
10 45 23 78 76 78
Output:
Second Largest Element: 67"""

numlist = list(map(int, input("Enter the number of elements: ").split(" ")))
# Fist remove the duplicate to avoid equal ranks ex: numlist[3]== numlist[-1]
unqlist = []
for x in numlist:
    if x not in unqlist:
        unqlist.append(x)
print(unqlist)

fMax = unqlist[0]
sMax = unqlist[1]

if sMax > fMax:
    fMax,sMax = sMax,fMax

listnum = unqlist[2:]
for num in listnum:
    if num > fMax:
        sMax = fMax
        fMax = num
    elif num > sMax:
        sMax = num
print(sMax)
print("="*50)
"""Q2. Remove all duplicate elements
Input:
[10,20,10,30,20,40,30]
Output:
[10,20,30,40]"""
numlist = list(map(int, input("Enter the number of elements: ").split(" ")))
unqlist = []
for x in numlist:
    if x not in unqlist:
        unqlist.append(x)
print(unqlist)
print("="*50)

"""Q3. Count Even and Odd Numbers
Input: [5,8,11,14,19,22]
Output:
Even Count: 3
Odd Count: 3"""
numlist = list(map(int, input("Enter the number of elements: ").split(" ")))
evenCount = 0
oddCount = 0
for num in numlist:
    if num%2 == 0:
        evenCount += 1
    elif num%2 != 0:
        oddCount += 1

print("Even count:", evenCount)
print("Odd Count:", oddCount)

"""Q4. Rotate List to the Right by one Postition
Input: [10,20,30,40,50]
Output: [50,10,20,30,40]"""
# in the output list the index run from -1 to 4 (excluded)
numlist = list(map(int, input("Enter the number of elements: ").split(" ")))
rotatedList = []
for j in range(-1,4):
    rotatedList.append(numlist[j])
print(rotatedList)
# or
numlist = list(map(int, input("Enter the number of elements: ").split(" ")))
rotatedlist = numlist[:]
i = 0
for j in range(-1,4):
    rotatedlist[i] = numlist[j]
    i += 1

print(rotatedlist)
print("="*50)

"""Q6. Merge Two Lists without Duplicate
Input:
List1: [10,20,30]
List2: [20,40,50]
Output: [10,20,30,40,50]"""
list1 = list(map(int, input("Enter the number of elements: ").split(" ")))
list2 = list(map(int, input("Enter the number of elements: ").split(" ")))
for x in list2:
    if x not in list1:
        list1.append(x)
print(list1)
print("="*50)

"""Q7. Find Missing Numbers Between Minimum and Maximum
Input: [1,2,4,6,9]
Output: [3,5,7,8]"""
numlist = list(map(int, input("Enter the number of elements: ").split(" ")))
def minandmax(numlist):
    maxNum = numlist[0]
    minNum = numlist[0]
    for num in numlist:
        if num > maxNum:
            maxNum = num
        if num < minNum:
            minNum = num
    return minNum, maxNum

print(minandmax(numlist))  

min,max = minandmax(numlist)
missingNumbers = [s for s in range(min+1,max) if s not in numlist]
print(missingNumbers)

"""Q8. Separate Positive and Negative Numbers
Input: [-5.10,-8,25,30,-2]
Output:
Positive: [10,25,30]
Negative: [-5,-8,-2]"""
numlist = list(map(int, input("Enter the number of elements: ").split(" ")))
Positive = [s for s in numlist if s>0]
Negative = [s for s in numlist if s<0]
print(Positive)
print(Negative)

# or 
Positive = []
Negative = []
for num in numlist:
    if num >0:
        Positive.append(num)
    elif num <0:
        Negative.append(num)
print(Positive)
print(Negative)

"""Q9. Find the Frequency of Every Element
Input: [10,20,10,30,20,10]
Output:
10->3
20->2
30->1"""
# first find the unique list
numlist = list(map(int, input("Enter the number of elements: ").split(" ")))
unqlist = []
for num in numlist:
    if num not in unqlist:
        unqlist.append(num)

for i in unqlist:
    count = 0
    for j in numlist:
        if i==j:
            count += 1
    print(f"{i}->{count}")
print("or as")
# or
for i in unqlist:
    count = numlist.count(i)
    print(f"{i}->{count}")
print("="*50)

"""Q10. Find the largest Difference
Input: [12,45,8,30,60]
Output: Largest Difference: 52"""
# NOTE: the difference is always largest between a very large number and very small number
# therefore first find min and max value in a give list use Q7. CODE
numlist = list(map(int, input("Enter the number of elements: ").split(" ")))
def minandmax(numlist):
    maxNum = numlist[0]
    minNum = numlist[0]
    for num in numlist:
        if num > maxNum:
            maxNum = num
        if num < minNum:
            minNum = num
    return minNum, maxNum

print(minandmax(numlist))  

min,max = minandmax(numlist)
print(max-min)
print("="*50)

"""Q11. Reverse Every Alternate Element Pair
Input: [10,20,30,40,50,60]
Output: [20,10,40,30,60,50]"""
numlist = list(map(int, input("Enter the number of elements: ").split(" ")))
evenIndex = []
oddIndex = []
if len(numlist)%2==0:
    for i in range(len(numlist)):
        if i%2 == 0:
            evenIndex.append(numlist[i])
        elif i%2 !=0:
            oddIndex.append(numlist[i])
    print(evenIndex)
    print(oddIndex)
    result = []
    for i in range(len(evenIndex)):
        result.extend([oddIndex[i],evenIndex[i]])
else:
    print("Uequal pairs")
print(result)
print("="*50)

"""Q12. Find the First Repeating Element
Input: [5,8,10,5,20,8]
Output: Fist Repeating Element: 5 """
numlist = list(map(int, input("Enter the number of elements: ").split(" ")))
seenList = []
i = 0
n = len(numlist)
while i<n:
    currentNum = numlist[i]
    if currentNum in seenList:
        print(numlist[i])
        break
    else:
        seenList.append(numlist[i])
    i+=1
print("="*50)

"""Q13. Move All Zeros to the End"""
numlist = list(map(int, input("Enter the number of elements: ").split(" ")))
zerolist = []
nonZerolist = []
for x in numlist:
    if x == 0:
        zerolist.append(x)
    else:
        nonZerolist.append(x)
result = nonZerolist + zerolist
print(result)

"""Q14. Check Whether Two lists are identical
Input: 
List1: [10,20,30]
List2: [10,20,30]"""
list1 = list(map(int, input("Enter the number of elements: ").split(" ")))
list2 = list(map(int, input("Enter the number of elements: ").split(" ")))
isIdentical = True
if len(list1)==len(list2):
    for i in range(len(list1)):
        if list1[i]!= list2[i]:
            isIdentical = False
            break

else:
    isIdentical = False
if isIdentical:
    print("Lists are Identical")
else:
    print("Lists are not Identical")

"""Q15. Find All pairs whose Sum equals a Given Number
Input:
List: [2,4,3,5,7,8]
Target: 10"""
numlist = list(map(int, input("Enter the number of elements: ").split(" ")))
Target = int(input("Enter the number: "))
l = len(numlist)
for i in range(l):
    for j in range(i+1,l):
        if numlist[i]+numlist[j] == Target:
            k = (numlist[i],numlist[j])
            print(k)
                