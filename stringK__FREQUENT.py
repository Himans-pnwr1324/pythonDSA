def top_k_frequent(words, k):
    # STEP 1: Calculate word frequencies
    frequency_map = {}
    for word in words:
        frequency_map[word] = frequency_map.get(word, 0) + 1

    # Get all unique words
    unique_words = list(frequency_map.keys())

    # STEP 2: Custom sort
    # -frequency_map[w] sorts frequency descending (highest first)
    # w sorts the string ascending (alphabetical A-Z first)
    unique_words.sort(key=lambda w: (-frequency_map[w], w))

    # STEP 3: Return the top k elements
    return unique_words[:k]


if __name__ == "__main__":
    words_list = ["priya", "arpit", "rahul", "priya", "arpit", "bhaiya"]

    print("If k = 2:", top_k_frequent(words_list, k=2))
    print("If k = 3:", top_k_frequent(words_list, k=3))
