"""The key a title is shelved by.

A leading "The", "A" or "An" is set aside, and case doesn't matter, so "The Hobbit" sits with "hobbit".
"""

ARTICLES = {"the", "a", "an"}


def shelf_key(title):
    words = title.split()
    if len(words) > 1 and words[0].casefold() in ARTICLES:
        words = words[1:]
    return " ".join(words).casefold()


def shelf_order(titles):
    return sorted(titles, key=shelf_key)
