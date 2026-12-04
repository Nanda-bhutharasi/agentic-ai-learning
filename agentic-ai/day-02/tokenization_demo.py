import re

def tokenize(text):
    return re.findall(r"\w+|[^\w\s]", text)


def build_vocabulary(tokens):
    vocabulary = {}

    for token in tokens:
        if token not in vocabulary:
            vocabulary[token] = len(vocabulary)

    return vocabulary


def encode(tokens, vocabulary):
    return [vocabulary[token] for token in tokens]


def decode(token_ids, vocabulary):
    reverse_vocab = {value: key for key, value in vocabulary.items()}
    return [reverse_vocab[token_id] for token_id in token_ids]


text = "I am learning Agentic AI!"

tokens = tokenize(text)
vocabulary = build_vocabulary(tokens)

token_ids = encode(tokens, vocabulary)
decoded_tokens = decode(token_ids, vocabulary)

print("Original text:", text)
print("Tokens:", tokens)
print("Vocabulary:", vocabulary)
print("Token IDs:", token_ids)
print("Decoded tokens:", decoded_tokens)