import string

with open("input.txt", "r") as file:
        content = file.read()

total_characters = len(content)

content = content.lower()

vowels = "aeiou"

count = 0

for i in content:
    if i in vowels:
        count += 1

print("total vowels:",count)           