def number_of_words(s):
    if s == "":
        return 0
    else:
        words = 1
        for char in s:
            if char == " ":
                words += 1
        return words

def array_of_words_longest_first(s):
    if s == "":
        return []
    else:
        array_of_words = []
        start = 0
        for i in range(len(s)):
            if s[i] == " ":
                array_of_words.append(s[start:i])
                start = i+1
        array_of_words.append(s[start:])
        array_sorted = sorted(array_of_words, key=len)
        array_sorted_reversed = array_sorted[::-1]
        return array_sorted_reversed

def array_of_words_alphabetical(s):
    if s == "":
        return []
    else:
        array_of_words = []
        start = 0
        for i in range(len(s)):
            if s[i] == " ":
                array_of_words.append(s[start:i])
                start = i+1
        array_of_words.append(s[start:])
        return sorted(array_of_words, key=str.casefold)