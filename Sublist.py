numbers = [4, 2, -3, 1, 6]

n = len(numbers)
found = False

for start in range(n):
    total = 0
    for end in range(start, n):
        total += numbers[end]
        if total == 0:
            print("Sublist with sum 0:", numbers[start:end+1])
            found = True

if not found:
    print("No sublist with sum 0 found")