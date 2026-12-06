def word_count(text):
    """Return the number of words in a piece of text."""
    return len(text.split())


def longest_word(text):
    words = text.split()
    if not words:
        return ""
    return max(words, key=len)


if __name__ == "__main__":
    sample = "Copilot can help with small, boring tasks like counting words."
    print("words:", word_count(sample))
    print("longest:", longest_word(sample))
