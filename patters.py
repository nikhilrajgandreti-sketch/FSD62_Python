#Q1.
nums = []
for x in range(1,6):
    nums.append(x)
    numstr = [str(x)for x in nums]
    result = " ".join(numstr)
    print(result)

print("="*10)

#Q2
nums = []
for x in range(5,0,-1):
    nums.append(x)
    numstr = [str(x)for x in nums]
    result = " ".join(numstr)
    print(result)

print("="*10)

#Q3
nums = []
for x in range(1,6):
    nums.append(x)
    nums.sort(reverse=True)
    numstr = [str(x) for x in nums]
    result = " ".join(numstr)
    print(result)

print("="*10)

#Q4
nums = []
for x in range(5,0,-1):
    nums.append(x)
    nums.sort()
    numstr = [str(x) for x in nums]
    result = " ".join(numstr)
    print(result)

print("="*10)

#Q5
for i in range(5):
    nums = [s for s in range(5,i,-1)]
    numstr = [str(s) for s in nums]
    result = " ".join(numstr)
    print(result)

print("="*10)

#Q6
for i in range(6,1,-1):
    nums = [s for s in range(1,i)]
    numstr = [str(s) for s in nums]
    result = " ".join(numstr)
    print(result)

print("="*10)

#Q7
for i in range(1,6):
    nums = [s for s in range(i,6)]
    numstr = [str(s) for s in nums]
    result = " ".join(numstr)
    print(result)

print("="*10)

#Q8
for i in range(6,0,-1):
    nums = [s for s in range(1,i)]
    nums.sort(reverse=True)
    numstr = [ str(s) for s in nums]
    result = " ".join(numstr)
    print(result)

print("="*10)

#Q9
total = " "
numbers = [x for x in range(1,6)]
for num in numbers:
    total += " " + str(num)
    print(f"{total:>15}")

print("="*10)

#Q10
total = " "
numbers = [x for x in range(1,6)]
for num in numbers:
    total = str(num) + " " + total
    print(f"{total:>15}")

print("="*10)

#Q11
total = " "
numbers = [x for x in range(5,0,-1)]
for num in numbers:
    total += " " + str(num)
    print(f"{total:>15}") 

print("="*10)

#Q12 
total = " "
numbers = [x for x in range(5,0,-1)]
for num in numbers:
    total = str(num) + " " + total
    print(f"{total:>15}")

print("="*10)

#Q13
for i in range(6):
    numbers = [x for x in range(5,i,-1)]
    numstr = [str(x) for x in numbers]
    result =  " ".join(numstr)
    print(f"{result:>15}")

print("="*10)

#Q14 
for i in range(5,0,-1):
    numbers = [x for x in range(i,0,-1)]
    numstr = [str(x) for x in numbers]
    result = " ".join(numstr)
    print(f"{result:>15}")

print("="*10)

#Q15
for i in range(6,0,-1):
    numbers = [x for x in range(1,i)]
    numstr = [str(x) for x in numbers]
    result = " ".join(numstr)
    print(f"{result:>15}")

print("="*10)

#Q16
for i in range(1,6):
    numbers = [x for x in range(i,6)]
    numstr = [str(x) for x in numbers]
    result = " ".join(numstr)
    print(f"{result:>15}")
    