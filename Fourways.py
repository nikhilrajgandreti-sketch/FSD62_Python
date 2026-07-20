# Following are the four ways to find prime number between starting and ending point

#1. Nested For LOOPS
s = int(input("Enter the start number: "))
e = int(input("Enter the end number: "))
for i in range(s, e+1):
    is_prime = True
    for j in range(2, i):
        if i%j == 0:
            is_prime = False
            break
    if is_prime:
        print(i, end=" ")
print("\n")
#2.Nested While Loops
s = int(input("Enter the start number: "))
e = int(input("Enter the end number: "))
while s <= e:
    num = 2
    is_prime = True
    while num < s:
        if s%num == 0:
            is_prime = False
            break
        num += 1
    if is_prime:
        print(s, end=" ")
    s += 1
print("\n")
#3.WHILE LOOP inside For loop
s = int(input("Enter the start number: "))
e = int(input("Enter the end number: "))
for i in range(s, e+1):
    is_prime = True
    num = 2
    while num < i:
        if i%num == 0:
            is_prime = False
            break
        num += 1
    if is_prime:
        print(i, end=" ")
print("\n")
#4.For loop inside While loop
s = int(input("Enter the start number: "))
e = int(input("Enter the end number: "))
while s <= e:
    is_prime = True
    for i in range(2, s):
        if s%i == 0:
            is_prime = False
            break
    if is_prime:
        print(s, end=" ")
    s += 1