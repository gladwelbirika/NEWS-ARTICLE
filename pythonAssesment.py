import re
from collections import Counter


def count_specific_word(text, search_word):
    """Count how many times search_word appears as a whole word in text."""
    if not text or not search_word:
        return 0

    words = re.findall(r"\b\w+\b", text.lower())
    return words.count(search_word.lower())


def identify_most_common_word(text):
    """Return the most common word in the text, or None for empty input."""
    if not text:
        return None

    words = re.findall(r"\b\w+\b", text.lower())
    if not words:
        return None

    counter = Counter(words)
    return counter.most_common(1)[0][0]


def calculate_average_word_length(text):
    """Return the average length of words in text, excluding punctuation."""
    if not text:
        return 0

    words = re.findall(r"\b\w+\b", text)
    if not words:
        return 0

    total_length = 0
    for word in words:
        total_length += len(word)

    average = total_length / len(words)
    return round(average, 2)


def count_paragraphs(text):
    """Return the number of paragraphs, defined by blank lines between text blocks."""
    if text == "":
        return 1

    paragraphs = [p for p in re.split(r"\n\s*\n", text.strip()) if p.strip()]
    return len(paragraphs) if paragraphs else 1


def count_sentences(text):
    """Return the number of sentences based on ., !, and ? punctuation."""
    if text == "":
        return 1

    sentence_parts = re.split(r"[.!?]+", text)
    count = 0
    index = 0
    while index < len(sentence_parts):
        if sentence_parts[index].strip():
            count += 1
        index += 1

    return count if count else 1


def read_file(filename):
    """Read the contents of the provided file."""
    try:
        with open(filename, "r", encoding="utf-8") as file:
            return file.read()
    except FileNotFoundError:
        return ""


def main():
    print("TEXT ANALYSIS PROGRAM")
    filename = input("Enter the name of the news article file: ")
    text = read_file(filename)

    if not text:
        print("File is empty or not found.")
    else:
        search_word = input("Enter the word to count: ")
        print("\nAnalysis Results")
        print("----------------")
        print("Specific word count:", count_specific_word(text, search_word))
        print("Most common word:", identify_most_common_word(text))
        print("Average word length:", calculate_average_word_length(text))
        print("Paragraph count:", count_paragraphs(text))
        print("Sentence count:", count_sentences(text))


if __name__ == "__main__":
    main()