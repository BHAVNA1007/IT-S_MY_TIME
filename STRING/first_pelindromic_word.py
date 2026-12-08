words = ["abc","car","ada","racecar","cool"]

def first_word(words:list)->str:
    res = ""
    for word in words:
        rev = word[::-1]

        if word == rev:
            res += word
            break
    return res    
print(first_word(words))        