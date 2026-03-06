#Non-repeating element
numbers = [4, 5, 1, 2, 0, 4, 5, 2]
for i in numbers:
    if numbers.count(i)==1:
        print("First non-repeating element",i)
        break