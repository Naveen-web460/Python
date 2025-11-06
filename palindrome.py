num=int(input('enter a number'))
original=num
sum=0
r=0
while(num>0):
    r=num%10
    sum=sum*10+r
    num=num//10;
if original==sum:
    print('palindrome',sum);
else:
    print('not palindrome');
    
