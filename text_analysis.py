import string

def analyze_sentence(sentence):
    sentence = sentence.lower()
    for i in string.punctuation:
        sentence = sentence.replace(i,"")
    words = sentence.split()
    if len(words)== 0:
        print("empty input")
        return
    total_words = len(words)
    unique_words = len(set(words))
    frequency = {}
    for i in words:
        if i in frequency:
            frequency[i] += 1
        else:
            frequency[i] = 1
    Smallest_words = words[0]
    for i in words:
        if len(i) < len(Smallest_words):
           Smallest_words = i
    sorted_words = sorted(frequency.items(),key=lambda x:(-x[1],x[0]))
    
    print("total words:",total_words)
    print("Unique words:",unique_words)
    print("Smallest words:",Smallest_words)
    
    print("\n words frequency:")
    for words,count in sorted_words:
        print(words+":",count)
        
sentence = input("enter sentence:")
analyze_sentence(sentence)