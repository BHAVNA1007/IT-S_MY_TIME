name = "bhavna"

def freqOfChar(name:str)->str:
    freq = {}
    for ch in name:
        if ch in freq:
            freq[ch] += 1
        else:
            freq[ch] = 1

    max_ch = ""
    max_freq = 0   

    for ch in freq:
        if freq[ch] > max_freq:

            max_freq = freq[ch]
            max_ch = ch

    return max_ch, max_freq
print(freqOfChar(name))                 
