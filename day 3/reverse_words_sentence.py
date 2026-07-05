# Reverse every word in a sentence without reversing the sentence order

sentence = "I am a superstar"

words_in_sentence = sentence.split(" ")

reversed_words = []

for each_word in words_in_sentence:
  reversed_words.append(each_word[::-1])

print(" ".join(reversed_words))