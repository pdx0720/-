
words = ["AI","ai","Data","data","MODEL","model"]
word_count = {}
for w in words:
    w = w.lower()
    word_count[w] = word_count.get(w,0) + 1
for word, count in word_count.items():
    print(f"{word}: {count}")