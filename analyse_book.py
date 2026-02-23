def word_frequency(book_filename):
    """
    We want to know how many times each word appears in the book,
    :param book_filename: name of the book
    :return: number of times each word appears in the book
    """
    word_dict = {}
    special_characters = ".,!?:;:\n"
    with open(book_filename) as f:
        for line in f:
            for c in special_characters:
                line = line.replace(c, "")
            line = line.lower()
            words = line.split(" ")
            for word in words:
                if word not in word_dict:
                    word_dict[word] = 1
                else:
                    word_dict[word] = word_dict[word] + 1
    return word_dict

word_dict = word_frequency("book.txt")
print(word_dict)
print(len(word_dict))
