def reverse_words(sentence):
    return ' '.join(sentence.split()[::-1])

# Example
text = "the sky is blue"
print(reverse_words(text))

def reverse_word(text):
    return ' '.join(text.split()[::-1])

text = "hello world"
print(reverse_word(text))

def reverse_words(sentence):
    words = sentence.split()
    reversed_words = []
    for i in range(len(words) - 1, -1, -1):
        reversed_words.append(words[i])
    return ' '.join(reversed_words)

text = "the sky is blue"
print(reverse_words(text))

def reverse_word(txt):
    words = txt.split()
    revers_txt =[]
    for i in range(len(txt)-1,-1,-1):
        revers_txt.append(words[i])
    return ''.join(revers_txt)
txt ="HELLO WORLD"
print(reverse_words(txt))

def reverse_words(sentence):
    return ' '.join(reversed(sentence.split()))

text = "the sky is blue"
print(reverse_words(text))

def reverse_words(text):
    return ' '.join(reversed(text.split()))

text = "hello world"
print(reverse_words(text))