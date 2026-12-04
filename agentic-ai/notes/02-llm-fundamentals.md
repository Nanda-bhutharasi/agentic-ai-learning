# Day 2 --- Large Language Model (LLM) Fundamentals

> **Goal:** Understand how a modern LLM receives a prompt, represents
> it, uses context, and generates a response.
>
> Topics: LLM architecture and working, tokens and tokenization,
> embeddings, Transformer architecture, attention, next-token
> prediction, and context windows.

------------------------------------------------------------------------

## 1. LLM architecture and working

### Definition

A **Large Language Model (LLM)** is a machine-learning model trained on
large amounts of text (and, in some systems, other data) to process and
generate language. Many modern LLMs use the **Transformer**
architecture.

An LLM learns patterns during training. When given a prompt, it
processes the input and generates an output, commonly by predicting one
token at a time.

### Real-world example

You ask an assistant: `Explain Java in simple words.` A simplified
processing pipeline is:

``` text
Your prompt
    |
    v
Tokenization       -> split text into tokens
    |
    v
Token IDs          -> represent tokens as numbers
    |
    v
Embeddings         -> map IDs to numerical vectors
    |
    v
Transformer        -> process context and relationships
    |
    v
Next-token choice  -> select a likely next token
    |
    v
Repeat generation  -> continue until a stopping condition
    |
    v
Response
```

The model is not simply looking up a stored answer. It uses patterns
learned during training and the current context to generate text.

### Training vs inference

**Training** is the process of adjusting a model's parameters using data
and a training objective.

``` text
Training examples -> training algorithm -> parameter updates -> trained model
```

**Inference** is using an already-trained model to produce an output.

``` text
User prompt -> trained model -> generated response
```

When you ask an AI assistant a question, it is generally performing
inference---not retraining itself from scratch.

**Remember:** Training = learning; inference = using what was learned.

------------------------------------------------------------------------

## 2. Tokens and tokenization

### Definition

A **token** is a unit of text processed by a language model. A token may
be a whole word, part of a word, punctuation, or another text unit.

**Tokenization** is the process of splitting text into tokens and
mapping those tokens to numerical IDs.

### Example

``` text
Text: "I love learning Python!"

Possible tokens:
["I", " love", " learning", " Python", "!"]
```

This is illustrative. Exact token boundaries depend on the model's
tokenizer. One word is not always one token.

### Token IDs

A tokenizer associates each token in its vocabulary with a numerical ID.

  Token        Illustrative ID
  ---------- -----------------
  I                         41
  love                     208
  learning                 615
  Python                   932
  !                          9

The example text might become `[41, 208, 615, 932, 9]`. These are
made-up IDs, not IDs from a real model.

``` text
Readable text -> tokenizer -> tokens -> token IDs -> embedding layer
```

Neural networks perform mathematical operations on numerical
representations, so the text must be converted into a form the model can
process.

### Common approaches

-   **BPE (Byte Pair Encoding):** Builds subword units by repeatedly
    merging frequent pairs of symbols during tokenizer training.
-   **WordPiece:** Builds a vocabulary of subword units; it is used by
    models such as BERT.

You do not need to implement these algorithms yet. The key idea is that
an unfamiliar word can be split into smaller pieces.

### Why tokens matter

1.  Many model APIs measure input/output usage in tokens.
2.  Context-window capacity is measured in tokens.
3.  Output-token limits can restrict response length.
4.  Tokenization determines how text is represented for the model.

**Remember:** Text -\> tokens -\> token IDs. A token is not necessarily
a complete word.

------------------------------------------------------------------------

## 3. Embeddings

### Definition

An **embedding** is a numerical vector---a list of numbers---that
represents an item such as a token, sentence, image, or document in a
mathematical space.

In an LLM, token IDs are used to look up learned token embedding
vectors. These vectors provide numerical representations that
neural-network layers can process.

### Analogy

Imagine describing people by their interests:

``` text
Person A: [Cricket, Music, Movies]
Person B: [Cricket, Music, Travel]
Person C: [Cooking, Gardening, Painting]
```

A and B have more interests in common than A and C. Embeddings represent
content using numbers so mathematical operations can capture useful
relationships.

### Semantic similarity example

Consider: - A: "I love dogs." - B: "I like puppies." - C: "The stock
market closed higher."

A suitable text-embedding model may place A and B closer together than
either is to C because their meanings are related.

``` text
       Meaning space (conceptual)

       A • "I love dogs."
        \
         • B "I like puppies."


                         C • "Stock market..."
```

Real embeddings usually have many dimensions, so this 2D sketch is only
an intuition.

### How embeddings fit into an LLM

``` text
Text -> tokenization -> token IDs -> embedding lookup -> vectors -> Transformer
```

Illustrative example:

``` text
Token ID: 41
Embedding: [0.12, -0.45, 0.87, 0.31, ...]
```

Real vectors usually contain many dimensions. Their values are learned
during training.

### Where embeddings are used

-   **Semantic search:** Find content by meaning, not just exact
    keywords.
-   **RAG:** Retrieve relevant document chunks for an LLM.
-   **Recommendations:** Find related items.
-   **Clustering:** Group similar text or other data.

### Token ID vs embedding

  -----------------------------------------------------------------------
  Token ID                            Embedding
  ----------------------------------- -----------------------------------
  Numerical identifier for a token    Vector of learned numerical values

  Usually one integer                 List of numbers

  Used to look up an embedding        Used as a numerical representation
                                      by the model
  -----------------------------------------------------------------------

**Remember:** A token ID identifies a token; an embedding represents it
as a vector.

------------------------------------------------------------------------

## 4. Transformer architecture

### Definition

A **Transformer** is a neural-network architecture that uses attention
mechanisms to combine information from different positions in a
sequence. It is the foundation of many modern LLMs.

### Why is it useful?

Language depends on context.

``` text
"The bank is near the river."
"I deposited money in the bank."
```

The word `bank` has different meanings in these sentences. The model
needs surrounding context to interpret it.

### Simplified decoder-style LLM flow

``` text
Input text
    |
    v
Tokenizer -> token IDs
    |
    v
Embeddings
    |
    v
Positional information
    |
    v
+---------------------------+
| Transformer block         |
|                           |
|  Self-attention           |
|       |                   |
|  Feed-forward network     |
+---------------------------+
    |
    v
Repeated Transformer layers
    |
    v
Output scores -> next-token selection
```

Exact model architectures vary; this diagram shows a simplified
decoder-style language model.

### Main parts

1.  **Embeddings:** Convert token IDs into vectors.
2.  **Positional information:** Provides information about token order.
    Different Transformer models implement this in different ways.
3.  **Self-attention:** Lets token representations use information from
    other tokens in the context.
4.  **Feed-forward network:** Applies learned transformations to token
    representations after attention.
5.  **Multiple layers:** Stack these operations to transform
    representations further.

Order matters:

``` text
"Dog bites man."
"Man bites dog."
```

Positional information helps the model distinguish sequences with the
same words in different orders.

### Encoder vs decoder (high-level)

-   **Encoder-style:** Builds representations of input text; BERT is a
    well-known example.
-   **Decoder-style:** Generates text token by token; GPT-style models
    are examples.
-   **Encoder-decoder:** Uses an encoder to process input and a decoder
    to generate output; the original Transformer used this structure.

**Remember:** Transformer is the architecture. Attention is one
important mechanism inside it.

------------------------------------------------------------------------

## 5. Attention mechanism

### Definition

**Attention** is a mechanism that lets a model combine information from
different tokens, giving different weights to information depending on
the current context.

In **self-attention**, each token's representation can use information
from other tokens in the same sequence.

### Analogy

Read this sentence:

`Ravi put the book on the table because it was heavy.`

To understand what `it` refers to, you use the surrounding words.
Attention is a learned mathematical mechanism that helps a model
represent relationships between tokens. It is not exactly the same as
human attention.

### Query, Key, and Value (Q, K, V)

Self-attention uses three learned projections:

-   **Query (Q):** What information is this token looking for?
-   **Key (K):** What information does each token offer for matching?
-   **Value (V):** What information is passed along if that token is
    relevant?

Analogy:

  Component   Analogy
  ----------- ----------------------------------
  Query       Your search request
  Key         Labels used to match information
  Value       The actual information returned

### Simplified flow

``` text
Input token representations
       |
   +---+---+
   |   |   |
   Q   K   V
   |   |   |
   + compare +
       |
Attention scores
       |
Softmax weights
       |
Weighted combination of values
       |
Updated token representation
```

At a high level, scaled dot-product attention is:

``` text
Attention(Q, K, V) = softmax(QKᵀ / √dₖ) V
```

Understand the flow before memorising the formula: 1. Compare queries
with keys. 2. Convert scores into weights using softmax. 3. Use the
weights to combine value vectors.

In decoder-style LLMs, **causal masking** prevents a position from using
future tokens while predicting the next token. This preserves
left-to-right generation.

**Remember:** Attention helps the model combine information from tokens
according to context.

------------------------------------------------------------------------

## 6. Next-token prediction

### Definition

**Next-token prediction** is the process of estimating which token
should come next, given the tokens that came before it.

Many autoregressive LLMs generate text by repeatedly predicting and
adding one token at a time.

### Example

Input:

``` text
The sun rises in the
```

The model calculates scores/probabilities for possible next tokens.
Illustrative probabilities:

  Possible token     Example probability
  ---------------- ---------------------
  east                              0.70
  morning                           0.15
  sky                               0.10
  house                             0.05

These numbers are made up for illustration. A decoding strategy selects
a token. If `east` is selected, the context becomes:

``` text
The sun rises in the east
```

The model then predicts another token.

### Generation loop

``` text
Prompt
  |
  v
Predict next token
  |
  v
Select token
  |
  v
Append token to context
  |
  v
Run model again
  |
  +------ repeat until stopping condition
  |
  v
Completed response
```

The model does not normally generate an entire paragraph in one
prediction. Autoregressive generation proceeds token by token, although
applications may stream the output as it is produced.

### Why can the same prompt produce different answers?

The model may assign probabilities to several possible next tokens.
Decoding settings influence selection. For example, a higher temperature
generally makes the probability distribution flatter and can produce
more varied outputs; a lower temperature generally favours more likely
tokens.

**Remember:** Predict a token, append it to the context, and repeat.

------------------------------------------------------------------------

## 7. Context window

### Definition

A **context window** is the maximum amount of tokenised information a
model can consider in a single request or interaction, according to that
model's context limit.

The context may include: - System and developer instructions - User
messages - Earlier conversation messages - Tool results - Retrieved
documents or other input - Space used for generated output

Exact accounting depends on the model and API.

### Analogy: A desk with limited space

Imagine a desk with limited space. You can place books, notes, and
documents on it, but you cannot keep adding material forever. A context
window is similar: it limits how much information is available in the
model's current processing context.

### Example (illustrative 32,000-token limit)

``` text
Instructions                         2,000 tokens
Conversation history                 5,000 tokens
Uploaded document                   18,000 tokens
Space reserved for response          4,000 tokens
                                    -------------
Total                               29,000 tokens
Remaining capacity                   3,000 tokens
```

This is a simplified example. Actual APIs may account for output limits
and other details differently.

### What if the context is too large?

An application can: - Summarise or remove older conversation messages. -
Split a large document into chunks. - Retrieve only relevant chunks. -
Reduce the amount of history included. - Use a model with a larger
context limit.

This connects to **RAG (Retrieval-Augmented Generation)**. Instead of
placing an entire knowledge base into every prompt, a RAG system
retrieves relevant pieces for the current question.

### Context window vs memory

  -----------------------------------------------------------------------
  Context window                      Memory
  ----------------------------------- -----------------------------------
  Information available in the        Information stored or summarised
  current processing context          for possible later use

  Has a token capacity                Depends on the application's
                                      storage and memory design

  Used while processing the current   May be retrieved and added to a
  request                             later request
  -----------------------------------------------------------------------

An application may store information for a long time, but the model
still processes supplied information within its current context.

**Remember:** Context window = token capacity for information the model
can consider in a request. A larger window does not guarantee perfect
recall or understanding.

------------------------------------------------------------------------

## 8. How all seven concepts connect

``` text
                    USER PROMPT
                         |
                         v
                   TOKENIZATION
                 Text -> token IDs
                         |
                         v
                    EMBEDDINGS
                Token IDs -> vectors
                         |
                         v
              POSITIONAL INFORMATION
                  Represent order
                         |
                         v
                TRANSFORMER LAYERS
                +----------------+
                | Self-attention |
                | Feed-forward   |
                +----------------+
                         |
                         v
                   OUTPUT SCORES
                         |
                         v
               NEXT-TOKEN SELECTION
                         |
                         v
                Add token to context
                         |
                         +---- repeat
                         |
                         v
                  FINAL RESPONSE

The CONTEXT WINDOW limits how much tokenised information
can be considered in the process.
```

### One-line revision

  -----------------------------------------------------------------------
  Concept                             Remember it as
  ----------------------------------- -----------------------------------
  LLM architecture                    Pipeline that processes a prompt
                                      and generates an answer

  Tokens                              Text is split into units and mapped
                                      to IDs

  Embeddings                          Token IDs are mapped to learned
                                      vectors

  Transformer                         Neural-network architecture using
                                      attention and other layers

  Attention                           Combines information from relevant
                                      tokens using learned weights

  Next-token prediction               Predict a token, append it, and
                                      repeat

  Context window                      Token capacity available for the
                                      current context
  -----------------------------------------------------------------------

------------------------------------------------------------------------

## 9. Practical Python: Basic tokenization demonstration

This small exercise demonstrates splitting text and assigning IDs. It is
**not** a real LLM tokenizer and does not implement BPE or WordPiece.

``` python
import re


def tokenize(text):
    return re.findall(r"\\w+|[^\\w\\s]", text)


def build_vocabulary(tokens):
    vocabulary = {}

    for token in tokens:
        if token not in vocabulary:
            vocabulary[token] = len(vocabulary)

    return vocabulary


def encode(tokens, vocabulary):
    return [vocabulary[token] for token in tokens]


def decode(token_ids, vocabulary):
    reverse_vocabulary = {
        token_id: token
        for token, token_id in vocabulary.items()
    }
    return [reverse_vocabulary[token_id] for token_id in token_ids]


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
```

### What this demonstrates

1.  `tokenize()` splits text into word-like pieces and punctuation.
2.  `build_vocabulary()` assigns an integer ID to each unique token.
3.  `encode()` converts tokens to IDs.
4.  `decode()` converts IDs back to tokens.

**Limitations:** This does not learn subword merges, create embeddings,
use a Transformer, or predict the next token. It only demonstrates the
basic text-to-ID idea.

------------------------------------------------------------------------

## 10. Quick revision questions

Try answering without looking at the notes.

1.  What is the difference between training and inference?
2.  What is a token? Is one word always one token?
3.  Why does an LLM need token IDs?
4.  What is an embedding, and how is it different from a token ID?
5.  What problem does positional information solve?
6.  What is the role of self-attention?
7.  What do Query, Key, and Value mean at a high level?
8.  How does next-token prediction generate a paragraph?
9.  What is a context window, and why can a long conversation exceed it?
10. How can RAG help when a full document collection cannot fit into the
    context window?

### Mini scenario

A user uploads a long PDF and asks:

`Summarise the section about database indexing.`

Explain: - How PDF text could be split into tokens. - Why embeddings
might be created for document chunks. - How retrieval could find the
relevant section. - How retrieved text enters the model's context. - How
the LLM generates the summary through next-token prediction.

------------------------------------------------------------------------

## 11. What to learn next

After these fundamentals, a useful sequence is:

1.  **Prompt engineering:** Give clear instructions and context.
2.  **LLM APIs:** Send prompts to a model from Python.
3.  **Structured outputs:** Request predictable JSON responses.
4.  **Tool calling:** Let a model request that an application execute a
    function.
5.  **RAG:** Connect an LLM to external documents and knowledge.
6.  **AI agents:** Combine models, tools, state, and workflows.

> **Learning rule:** Understand the concept, explain it in your own
> words, implement a small example, review it, and then move forward.
> You do not need to memorise every formula on the first pass.
