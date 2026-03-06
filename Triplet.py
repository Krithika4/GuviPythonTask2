#Triplet
numbers=[10,20,30,9]
value=59
n=len(numbers)

for i in range(n):
    for j in range(i+1,n):
        for k in range(j+1,n):
            if numbers[i]+numbers[j]+numbers[k]==value:
                print("Triplets:",numbers[i],numbers[j],numbers[k])
