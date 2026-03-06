"""
Prime Number
->Greater than 1
->Divisible by 1 and itself
"""
prime=[10,501,22,37,100,999,87,351]
#creating new prim list
new_prime =[]
count=0
for num in prime:
    if num>1:
        for i in range(2,num):
            if num%i==0:
                break
        else:
            new_prime.append(num)
            count+=1
print("Prime Numbers",new_prime)
print("Total prime count",count)



