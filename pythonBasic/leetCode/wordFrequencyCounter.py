def wordFrequencyCounter(sentence):
    dic = {}
    
    for word in sentence:
        dic[word] = dic.get(word, 0) + 1  # Increment count

    # Print the word frequencies
    for key, value in dic.items():
        print(f"Word: {key}, Frequency: {value}")
    
    return dic  # Optional, in case you want to use the dictionary

# Example usage
wordFrequencyCounter(["apple", "banana", "apple", "orange", "banana", "apple"])
