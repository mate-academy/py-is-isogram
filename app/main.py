def is_isogram(word: str) -> bool:
    normalized_word = word.lower()
    return len(normalized_word) == len(set(normalized_word))
