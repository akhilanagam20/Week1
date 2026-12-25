
a = int(input("Enter number: "))
b = int(input("Enter number: "))
c = int(input("Enter number: "))

if (a > b and a > c):
    max = a
elif (b > c):
    max = b
else:
    max = c

if (a < b and a < c):
    min = a
elif (b < c):
    min = b
else:
    min = c

print("Maximum number is:", max)
print("Minimum number is:", min)
