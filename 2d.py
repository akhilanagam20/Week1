from numpy import *
a=array([[1,2,9],[4,5,6],[7,8,3]])
print(a)

print(size(a))
print(transpose(a))
print(ndim(a))
print(shape(a))

b=array([[10,20,30],[50,20,40],[80,60,70]])
print(sort(b))
print(a+b)
print(a-b)
print(a*b)
print(a@b)