n=int(input('enter input : '))
count1=0
count2=0
for i in range(1,n):
    if (i%2==0):
        count1+=1
    else :
        count2+=1
print('even numbers count',count1)
print('odd numbers count',count2)
