numbers = list(map(int, input("enter numbers: ").split()))
unique_numbers = []
for i in numbers :
    if i not in unique_numbers:
        unique_numbers.append(i)
print("Unique numbers:", unique_numbers)