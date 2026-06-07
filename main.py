def file(filename):
        with open(filename, "r") as f:
            lines = f.readlines()
            for line in lines:
                words = line.split()
                for word in words:
                    yield word
                     
gen = file("sample.txt")
print(next(gen))
print(next(gen))
print(next(gen))

word_count = {}

ignore = ["the", "a", "an", "is", "are", "of", "and", "in", "to", "it", "that", "was"]
for word in file("sample.txt"):
    word = word.lower()
    if word in ignore:
        continue
    if word in word_count:
        word_count[word] += 1
    else:
        word_count[word] = 1

print(word_count)

sorted_words = sorted(word_count.items(), key = lambda x: x[1], reverse = True)

print(f"Total words are: {sum(word_count.values())}")
print("\nTop 5 most repeated words are:")
for i, (word, count) in enumerate (sorted_words[:5], 1):
    print(f"{i}. {word} = {count} times")