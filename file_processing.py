import string
import json

try:

    with open("input.txt", "r") as file:
        content = file.read()

    total_characters = len(content)

    lines = content.splitlines()
    total_lines = len(lines)

    content = content.lower()

    for i in string.punctuation:
        content = content.replace(i, " ")

    words = content.split()

    total_words = len(words)

    unique_words = len(set(words))

    frequency = {}

    for i in words:
        if i in frequency:
            frequency[i] += 1
        else:
            frequency[i] = 1

    sorted_words = sorted(
        frequency.items(),
        key=lambda x: (-x[1], x[0])
    )

    top_words = dict(sorted_words[:3])

    if total_words > 0:

        total_length = 0

        for i in words:
            total_length += len(i)

        average_length = round(total_length / total_words, 2)

    else:
        average_length = 0.0

    report = {
        "total_lines": total_lines,
        "total_words": total_words,
        "total_characters": total_characters,
        "unique_words": unique_words,
        "top_words": top_words,
        "average_word_length": average_length
    }

    with open("report.json", "w") as file:
        json.dump(report, file, indent=4)

    print("Report generated successfully!")

except FileNotFoundError:
    print("Input file not found")

except PermissionError:
    print("Permission denied")

except OSError as e:
    print("File error:", e)