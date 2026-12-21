"""Split text into words by walking it character by character.

A word is a run of letters or digits. An apostrophe between two letters stays inside the word ("don't").
Everything else, hyphens included, separates words.
"""


def _is_word_char(ch):
    return ch.isalnum()


def tokens(text):
    words = []
    current = []
    for i, ch in enumerate(text):
        if _is_word_char(ch):
            current.append(ch)
        elif ch == "'" and current and i + 1 < len(text) and text[i + 1].isalpha():
            current.append(ch)
        else:
            if current:
                words.append("".join(current))
                current = []
    if current:
        words.append("".join(current))
    return words


def count_words(text):
    return len(tokens(text))
