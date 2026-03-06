n=int(input("Enter the number you want to find sum:"))
last=n%10
#To find first digit

temp=n
while temp>=10:
    temp=temp//10

first=temp

sum_digits=first+last
print("First digit:",first)
print("Last digit:",last)
print("Sum of the digits:",sum_digits)