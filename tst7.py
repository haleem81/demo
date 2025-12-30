sentence = "Data engineering requires good Python skills and SQL knowledge"
words = sentence.split()
word_count ={}

for word in words:
    word_count[word] = word_count.get(word , 0) + 1

print(word_count)

print("----------------------------------------------")
sentence = "Data engineering requires good Python skills and SQL knowledge"
words = sentence.split()
word_count ={}

for word in words:
    if word in word_count:
        word_count[word] +=1
    else:
        word_count[word]=1
print(word_count)
print("----------------------------------------------")

from collections import Counter

sentence = "Data engineering requires good Python skills and SQL knowledge"
word_count = Counter(sentence.split())
print(dict(word_count))

