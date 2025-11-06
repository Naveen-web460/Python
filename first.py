a=float(input("enter a first number"))
b=float(input("enter second value"))
c=float(input("enter a third value"))
if a>=b and a>=c:
    largest=a
elif b>=a and b>=c:
    largest=b
else:
     largest=c
print("the largest number is",largest)
