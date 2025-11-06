start=int(input("enter a starting point value"))
end=int(input("enter ending value"))
for num in range(1,end+1): 
    if num>1:
        for i in range(2,num):
            if num%i==0:
                break
        else:
         print(num)
                
    
