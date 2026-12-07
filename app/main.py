def is_isogram(word: str) -> bool:
    if not isinstance(word, str):
        raise TypeError("word must be a string")
    lowered = word.lower()
    return len(lowered) == len(set(lowered))
