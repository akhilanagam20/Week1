import math

print('right angled')
h=int(input('enter height'))
b=int(input("enter base"))
eqarea=(1/2)*b*h
print('area = ',eqarea)

print('isosceles')
h=int(input('enter height'))
b=int(input("enter base"))
eqarea=(1/2)*b*h
print('area = ',eqarea)

print('equlateral')
s=int(input('enter side'))
area=(math.sqrt(3)/4)*s**2
print('area = ',area)