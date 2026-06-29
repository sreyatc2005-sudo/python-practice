word = "hello"
char_count = {}
for ch in word:
    if ch in char_count:
        char_count[ch] +=1
    else:
        char_count[ch] = 1
for k,v in char_count.items():
    if v==1:
        print(k)
