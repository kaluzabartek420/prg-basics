import MyText

t = "An apple a day keeps the doctor away"
wordcount = MyText.number_of_words(t)
longest_first = MyText.array_of_words_longest_first(t)
alphabetical = MyText.array_of_words_alphabetical(t)

print("Text:", t)
print("Number of words:", wordcount)
print("Words from the longest: ", end="")
for i in range(wordcount):
    if i < wordcount - 2:
        print(longest_first[i], end=",")
    else:
        print(longest_first[i])
print("Words ordered alphabetically: ", end="")
for i in range(wordcount):
    if i < wordcount - 2:
        print(alphabetical[i], end=",")
    else:
        print(alphabetical[i])