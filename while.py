'''
for i in range(5):
    print(i)

for i in range(1,21):
    print(i)


i=1
while i<21:
    print(i)
    i=i+1
'''
n=int(input('n='))
sum=0
i=1
while i<=n:
    sum=sum+i
    i=i+1
print(sum)

num=int(input("Nun="))
sum=0
temp=num
while temp>0:
    digit=temp%10
    sum=sum+digit**3
    temp=temp//10
if num==sum:    
    print("Armstrong number")

else:
    print("It is not Armstrong number")














