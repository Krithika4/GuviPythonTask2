"""
Happy Numbers
"""
numbers = [10, 501, 22, 37, 100, 999, 87, 351]
count=0
for num in numbers:
    n=num
    happy=set()
    while n!=1 and n not in happy:
        happy.add(n)

        total=0
        temp=n
        while temp>0:
            digit=temp%10
            total=total+digit*digit
            temp=temp//10
        n=total
    if n==1:
        count+=1
print("Total Happy numbers",count)
