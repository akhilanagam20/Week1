a=int(input("enter amount "))
b=int(input("enter time"))
c=int(input("enter interest rate"))
interest=(a*b*c)/100
print('amount ',a,'time ',b, 'rate',c)
d=input('if it is ok then enter ok : ')
if (d=='ok'):
    print('interest = %d',interest)
    print('total amount u have to pay inreturn %d',a+interest)

