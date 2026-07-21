# NOTE: In the input() function call, space must be there between numbers

#Q1. Find the second largest number in the list
lts = list(map(int, input("Enter the numbers: ").split(' ')))
lts.sort(reverse=True)  #  sorting the list in a descending order
print(lts)
# Removing duplicates before finding the  second largest, otherwise  we will have a repeated max
# for example suppose there is a value (e.g. [5,5,3,2,1]) would wrongly give 5 as the "second highest".
uniqueSorted = []
for i in lts:
    if i not in uniqueSorted:
        uniqueSorted.append(i)
secondHighest = uniqueSorted[1]
print("The second highest:")
print(secondHighest)

print("\n")

#Q2. Find the second smallest number in the list
lts = list(map(int, input("Enter the numbers: ").split(' ')))
lts.sort()  # sorting the list in an ascending order 
print(lts)
# Same problem as with Q1 - remove duplicates before indexing so repeated minimums 
#  they don't give out a false "second smallest".
uniqueSorted = []
for i in lts:
    if i not in uniqueSorted:
        uniqueSorted.append(i)
secondSmallest = uniqueSorted[1]
print("The second smallest:")
print(secondSmallest)

#Q3. Remove the duplicate elements
lts = list(map(int, input("Enter the numbers along with their duplicates: ").split(' ')))
print("The list with duplicate elements:")
print(lts)
uniqueList = []
for i in lts:
    if i not in uniqueList:
        uniqueList.append(i)
print("The unique list:")
print(uniqueList)

#Q4. Merge two lists without duplicates
list1 = list(map(int, input("Enter the numbers: ").split(' ')))
list2 = list(map(int, input("Enter the number: ").split(' ')))
print(list1)
print(list2)
# list1 left outer join list2
for i in list2:
    if i not in list1:
        list1.append(i)
print(list1)

#Q5. Find the common elements between two lists
list1 = list(map(int, input("Enter the numbers: ").split(' ')))
list2 = list(map(int, input("Enter the number: ").split(' ')))
print(list1)
print(list2)
commonList = []
for x in list1:
    if x in list2 and x not in commonList:
        commonList.append(x)
print(commonList)

#Q6. Find the elements present only in the first list
list1 = list(map(int, input("Enter the numbers: ").split(' ')))
list2 = list(map(int, input("Enter the number: ").split(' ')))
print(list1)
print(list2)
result = []
# semi left join
for x in list1:
    if x not in list2:
        result.append(x)
print(result)

#Q7. Rotate list left by one position
lts = list(map(int, input("Enter the numbers: ").split(' ')))
firstElement = lts[0]
fromSecondEls = lts[1:]
rotatedListByLeft = fromSecondEls + [firstElement]
print(rotatedListByLeft)

#Q8. Rotate list right by one position
lts = list(map(int, input("Enter the numbers: ").split(' ')))
lastElement = lts[-1]
remainingEls = lts[:-1]
rotatedListByRight = [lastElement] + remainingEls
print(rotatedListByRight)

#Q9. Reverse a list without using reverse()
lts = list(map(int, input("Enter the numbers: ").split(' ')))
reversedList = lts[::-1]
print(reversedList)

#Q10. Move all zeros to the last
lts = list(map(int, input("Enter the numbers with zeros among them: ").split(' ')))
zeros = []
zerosLast = []
for x in lts:
    if x == 0:
        zeros.append(x)
    else:
        zerosLast.append(x)
zerosLast.extend(zeros)
print(zerosLast)


# Using functions
# Q1
def secondlargest(lst):
    lst.sort(reverse=True)
    uniqueSorted = []
    for x in lst:
        if x not in uniqueSorted:
            uniqueSorted.append(x)
    secondHighest = uniqueSorted[1]
    return secondHighest

print(secondlargest([10,5,20,8,15]))

print("/n")

#Q2
def secondSmallest(lst):
    lst.sort()
    uniqueSorted=[]
    for x in lst:
        if x not in uniqueSorted:
            uniqueSorted.append(x)
    secondSmallest = uniqueSorted[1]
    return secondSmallest

print(secondSmallest([10,5,20,8,15]))

print("/n")

#Q3
def uniqueList(lst):
    result = []
    for x in lst:
        if x not in result:
            result.append(x)
    return result

print(uniqueList([1, 2, 2, 3, 4, 4, 5]))

print("/n")

#Q4
def mergeList(lst1,lst2):
    for x in lst2:
        if x not in lst1:
            lst1.append(x)
    return lst1

print(mergeList([1,2,3,4],[3,4,5,6]))

print("/n")

#Q5
def intersection(lst1,lst2):
    result = []
    for x in lst1:
        if x in lst2 and x not in result:
            result.append(x)
    return result

print(intersection([1,2,3,4,5],[4,5,6,7]))

print("/n")

#Q6
def onlyleft(lst1,lst2):
    result = []
    for x in lst1:
        if x not in lst2:
            result.append(x)
    return result

print(onlyleft([1,2,3,4,5],[3,4,6]))

print("/n")

#Q7
def rotateLeft(lst):
    firstElement = lst[0]
    fromSecondEls = lst[1:]
    rotatedListByLeft = fromSecondEls + [firstElement]
    return rotatedListByLeft

print(rotateLeft([1,2,3,4,5]))

print("/n")

#Q8
def rotateRight(lst):
    lastElement = lst[-1]
    remainingEls = lst[:-1]
    rotatedListByRight = [lastElement] + remainingEls
    return rotatedListByRight

print(rotateRight([1,2,3,4,5]))

print("/n")

#Q9 
def reversed(lst):
    reversedList = lst[::-1]
    return reversedList

print(reversed([10,20,30,40]))

print("/n")

#Q10
def shiftzeros(lst):
    zeros = []
    zerosLast = []
    for x in lst:
        if x == 0:
            zeros.append(x)
        else:
            zerosLast.append(x)
    zerosLast.extend(zeros)
    return zerosLast
print(shiftzeros([1,0,2,0,3,0,4]))

