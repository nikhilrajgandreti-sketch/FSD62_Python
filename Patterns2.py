"""Python Patterns Programming - 20 Questrions
Instructions: Solve each pattern using Python. Understand the pattern and write the approach on paper
before writing the code.
Recommendeded Approach:
Understand the pattern -> Indentify rows -> Identify columns -> Find the condition -> write the Python code
-> Verify the output"""

#1. Right Angle Star Pattern
print("1Q.")
for i in range(1,6):
    for j in range(1,i+1):
        print("*",end="")
    print()
print("="*50)
print("2Q.")
#2. Inverted Right Angle Star Pattern
for i in range(5,0,-1):
    for j in range(1,i+1):
        print("*",end="")
    print()
print("="*50)
print("3Q.")
#3. Right Angle Number Pattern
for i in range(1,6):
    for j in range(1,i+1):
        print(j,end="")
    print()
print("="*50)
print("4Q.")
#4. Repeated Number Pattern
for i in range(1,6):
    for j in range(1,i+1):
        print(i,end="")
    print()
print("="*50)
print("5Q.")
#5. Inverted Number Pattern
for i in range(5,0,-1):
    for j in range(1,i+1):
        print(j,end="")
    print()
print("="*50)
print("6Q.")
#6. Continuous Number Pattern
num=1
for i in range(1,5):
    for j in range(1,i+1):
        print(num,end="")
        num+=1
    print()
print("="*50)
print("7Q.")
#7. Square Star Pattern
for i in range(1,6):
    for j in range(1,6):
        print("*",end="")
    print()
print("="*50)
print("8Q.")
#8. Square Number Pattern
for i in range(1,6):
    for j in range(1,6):
        print(j,end="")
    print()
print("="*50)
print("9Q.")
# 9. Increasing Number Pattern
for i in range(1,7):
    for j in range(1,i+1):
        print(i,end="")
    print()
print("="*50)
print("10Q.")
#10. Decreasing Number Pattern
for i in range(5,0,-1):
    for j in range(1,i+1):
        print(i,end="")
    print()
print("="*50)
print("11Q.")
#11. Centered Star Pattern
for k in range(1,6):
    for i in range(k,6):
        print(" ",end="")
    for j in range(1,k+1):
        print("*",end="")
    for l in range(1,k):
        print("*",end="")
    print()
print("="*50)
print("12Q.")
#12.Inverted Pyramid
for k in range(5,0,-1):
    for i in range(5,k,-1):
        print(" ",end="")
    for j in range(1,k+1):
        print("*",end="")
    for l in range(1,k):
        print("*",end="")
    print()
print("="*50)
print("13Q.")
#13. Number Pyramid
for k in range(1,6):
    for i in range(k,6):
        print(" ",end="")
    for j in range(1,k+1):
        print(j,end="")
    for l in range(1,k):
        print(j+1,end="")
        j+=1
    print()
print("="*50)
print("14Q.")
#14. Repeated Number Pyramid
for k in range(1,6):
    for i in range(k,6):
        print(" ",end="")
    for j in range(1,k+1):
        print(k,end="")
    for l in range(1,k):
        print(k,end="")
    print()
print("="*50)
print("15Q.")
#15. Diamond Star Pattern
for k in range(1,5):
    for i in range(k,5):
        print(" ",end="")
    for j in range(1,k+1):
        print("*",end="")
    for l in range(1,k):
        print("*",end="")
    print()
for k in range(3,0,-1):
    for i in range(5,k,-1):
        print(" ",end="")
    for j in range(1,k+1):
        print("*",end="")
    for l in range(1,k):
        print("*",end="")
    print()
print("="*50)
print("16Q.")
#16. Hollow Square Pattern
for i in range(1,6):
    for j in range(1,6):
        if i==1 or i==5 or j==1 or j==5:
            print("*",end="")
        else:
            print(" ",end="")
    print()
print("="*50)
print("17Q.")
#17. hollow Rectangle Pattern
for i in range(1,5):
    for j in range(1,9):
        if i==1 or i==4 or j==1 or j==8:
            print("*",end="")
        else:
            print(" ",end="")
    print()
print("="*50)
print("18Q.")
#18. Hollow Right Angle Triangle Pattern
for i in range(1,6):
    for j in range(1,i+1):
        if j==1 or j==i or i==5:
            print("*",end="")
        else:
            print(" ",end="")
    print()
print("="*50)
print("19Q.")
#19. Hollow Pyramid Pattern
for k in range(1,6):
    for i in range(k,6):
        print(" ",end="")
    for j in range(1,k+1):
        if j==1 or j==k+1 or k==5:
            print("*",end="")
        else:
            print(" ",end="")
    for l in range(1,k):
        if l==k-1 or k==5:
            print("*",end="")
        else:
            print(" ",end="")
    print()
print("="*50)
print("20Q.")
#20. Hollow Diamond Pattern
for k in range(1,5):
    for i in range(k,5):
        print(" ",end="")
    for j in range(1,k+1):
        if j==1 or j==k+1 or k==5:
            print("*",end="")
        else:
            print(" ",end="")
    for l in range(1,k):
        if l==k-1:
            print("*",end="")
        else:
            print(" ",end="")
    print()
for k in range(3,0,-1):
    for i in range(5,k,-1):
        print(" ",end="")
    for j in range(1,k+1):
        if j==1 or j==k+1 or k==5:
            print("*",end="")
        else:
            print(" ",end="")
    for l in range(1,k):
        if l==k-1:
            print("*",end="")
        else:
            print(" ",end="")
    print() 




