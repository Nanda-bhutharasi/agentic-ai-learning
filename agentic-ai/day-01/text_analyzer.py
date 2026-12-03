def count_characters(text):
    return len(text)


def count_words(text):
    return len(text.split())


def count_sentences(text):
    return sum(1 for char in text if char in ".?!")


def text_analyzer(text):

    if text=="":
        print("Total characters: 0",)
        print("Total words: 0")
        print("Total sentences: 0")
    else:
        print("Total characters:", count_characters(text))
        print("Total words:", count_words(text))
        print("Total sentences:", count_sentences(text))


text = """Python is an amazing programming language.
I am learning Agentic AI."""

empty_string=""

text_analyzer(empty_string)