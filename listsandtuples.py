#Python Ouestion For List & Tuples

"""1. Tuple is palindrome
Task: Check whether a tuple of numbers reads the same forwards and backwards. Input tuple of numbers;
Output boolean.
Example Input t = (1,2,3,2,1)
Example Output True"""
# enter series of numbers with a single space between them, result: datatype tuple
n = tuple(map(int, input("Enter the numbers: ").split(" ")))
print(n)
# reversing the tuple using indexing
reverseTuple = n[::-1]
print(reverseTuple)
# print() call to give boolean value
print(reverseTuple == n)

print("="*50)

"""2.All elements unique in tuple
Task Return True if every number in a tuple appears exactly once, otherwise False
Example Input t = (4,7,2,9)
Example Output True"""
n = tuple(map(int, input("Enter the numbers: ").split(" ")))
unqt = ()
firstEl = n[0]
is_uique = True
for i in range(1, len(n)):
    if firstEl == n[i]:
        is_uique = False
        break
    firstEl = i
print(is_uique)

print("="*50)

"""3. List to tuple without duplicates preserving order
Task Given a list of numbers, return a tuple with duplicates removed while keeping the original order of first
occurrences. Output tuple.
Example Input lst = [2,3,2,5,3,7]
Example Output (2,3,5,7)"""

def givetuple(lts):
    unqlts= []
    for i in lts:
        if i not in unqlts:
            unqlts.append(i)
    tpl = tuple(unqlts)
    return tpl

lts = [2,3,2,5,3,7]
print("The list was",lts)
print(givetuple(lts))

print("="*50)

"""4.Index of first maximum
Task Return the index (numbers) of the first occurrences of the maximum value in a tuple. Output number.
Example Input t = (1,9,5,9,3)
Example Output 1"""
def firstMax(tpl):
    maxval = max(tpl)
    index = []
    for i in range(len(tpl)):
        if tpl[i] == maxval:
            index.append(i)
    firstIndex,*restIndexs = index
    return firstIndex

tpl = tuple(map(int, input("Enter the numbers: ").split(" ")))
print(firstMax(tpl))

print("="*50)

"""5.Replace element in tuple
Task Given a tuple, an index, and a number, return a new tuple where the element at the given index is replaced by the number. If index is out of range return the original tuple. Output tuple. 
Example Input t = (10, 20, 30), index = 1, value = 99 
Example Output (10, 99, 30)"""
index = int(input("Enter the number of index: "))
value = int(input("Enter the value: "))
tpl = tuple(map(int, input("Enter the numbers: ").split(" ")))
indexes = [ x for x in range(len(tpl))]

if index in indexes:
    lts = list(tpl)
    lts[index] = value
    tpl = tuple(lts)
    print(tpl)
else:
    print("Index out of range, returing the tuple")
    print(tpl)
# or
def Replace(index, value,tpl):
    lts = [x for x in tpl]
    indexes = [i for i in range(len(lts))]
    if index in indexes:
        lts[index] = value
        return tuple(lts)
    else:
        return tpl
print(Replace(1,99,(10,20,30)))

print("="*50)

"""6.Filter pairs where first greater than second 
Task Given a list of 2‑element tuples (a, b), return a list of those tuples where a > b. Output list of tuples. Example Input pairs = [(3,1), (2,5), (7,4), (4,4)] 
Example Output [(3, 1), (7, 4)]"""
pairs = [(3,1),(2,5),(7,4),(4,4)]
result = []
for a,b in pairs:
    if a>b:
        result.append((a,b))
print(result)
#or
# generating nested tuples in a list
lts = list(map(int, input('Enter the numbers: ').split()))
pairs = []
# first picking even index values
for i in range(0,len(lts),2):
    # condition for odd number of items in the list
    if i+1<len(lts):
        pairs.append((lts[i],lts[i+1]))
    else:
        pairs.append((lts[i],))
result = []
for a,b in pairs:
    if a>b:
        result.append((a,b))
print(result)

print("="*50)

"""Two-sum exists in tuple  
Task Given a tuple of numbers and a target number T, return True if any two distinct elements sum to T, otherwise False. Output boolean.
Example Input t = (2, 4, 6, 3), T = 9  
Example Output True  (because 6 + 3 = 9)
"""
tpl= tuple(map(int,input("Enter the numbers: ").split(" ")))
T = int(input("Enter the target: "))
is_true = False
for i in range(len(tpl)):
    # nested loop is considerd to prevent IndexError: index out of range
    for j in range(i+1, len(tpl)):
        if (c:=tpl[i]+tpl[j])==T:
            is_true = True
print(is_true)

# or
tpl= tuple(map(int,input("Enter the numbers: ").split(" ")))
T = int(input("Enter the target: "))
is_true = False
seen = []
# a+b = T => b = T-a , checking for difference in each iteration ex (2, 4, 6, 3),T =9: 9-6 = 3 if 3 not in seen 
# then append 6, When next 9-3 = 6 is in seen so, is_true = True
for num in tpl:
    if (T-num) in seen:
        is_true = True
        break
    else:
        seen.append(num)
print(is_true)