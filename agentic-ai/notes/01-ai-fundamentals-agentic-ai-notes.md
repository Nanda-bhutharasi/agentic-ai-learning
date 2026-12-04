# AI Fundamentals --- Learning Notes

> **Purpose:** A practical foundation for learning Generative AI and
> Agentic AI.
>
> **Big picture:** AI is the broad field. Machine Learning is one way to
> build AI. Deep Learning is a type of Machine Learning. Generative AI
> describes systems that create new content. Large Language Models are a
> family of generative models focused on language. AI agents use models
> and tools to work toward goals.

------------------------------------------------------------------------

## 1. Artificial Intelligence (AI)

### Definition

**Artificial Intelligence (AI)** is the field of computer science
focused on creating systems that can perform tasks that normally require
human-like capabilities, such as understanding language, recognising
patterns, perceiving the world, reasoning, learning, solving problems,
and making decisions.

AI does **not** mean that a computer thinks or feels exactly like a
human. It means that a system can perform particular tasks associated
with intelligence.

### Real-world examples

-   **Google Maps:** Estimates traffic and suggests routes.
-   **Email spam filters:** Identify messages that are likely to be
    spam.
-   **Face unlock:** Recognises a face and checks whether it matches the
    enrolled user.
-   **Chess engines:** Evaluate possible moves and choose strong ones.
-   **Voice assistants:** Interpret spoken requests and respond or
    perform actions.

Some AI systems use learned models; others may use rules, search,
optimisation, or a combination of techniques.

### Simple diagram

``` text
                 ARTIFICIAL INTELLIGENCE
                           |
          +----------------+----------------+
          |                |                |
      Rule-based       Search and       Learning
       systems         planning          systems
                                           |
                                  Machine Learning
```

This is a simplified map, not a strict taxonomy of every AI technique.

### Remember

AI is the **overall field or goal**. It is not one particular algorithm
or product.

------------------------------------------------------------------------

## 2. Machine Learning (ML)

### Definition

**Machine Learning (ML)** is a branch of AI in which a computer system
learns patterns from data and uses those patterns to make predictions,
classifications, recommendations, or decisions, rather than relying only
on rules written explicitly by a programmer.

A model is trained using examples. During training, it adjusts its
internal parameters to reduce errors on the training objective. It can
then apply what it learned to new inputs.

### Real-world example: Email spam detection

Imagine building a spam detector.

1.  Collect many emails labelled `spam` or `not spam`.
2.  Give the examples to an ML training algorithm.
3.  The algorithm learns patterns that help distinguish the two
    categories.
4.  When a new email arrives, the trained model predicts whether it is
    spam.

The model may learn that certain combinations of words, links, sender
patterns, and other signals are associated with spam.

### Other examples

-   **Banking:** Estimate whether a transaction may be fraudulent.
-   **Shopping:** Recommend products based on browsing and purchase
    patterns.
-   **Healthcare research:** Estimate risk from patterns in medical data
    (a model supports, but does not replace, clinical judgement).
-   **Transport:** Predict estimated arrival times from historical and
    live traffic data.

### Basic ML workflow

``` text
       Training data
             |
             v
      ML algorithm
             |
        learns patterns
             |
             v
       Trained model
             |
        New input
             |
             v
          Prediction
```

### Common types of ML

  -----------------------------------------------------------------------
  Type                    What it learns from     Example
  ----------------------- ----------------------- -----------------------
  Supervised learning     Examples with known     Predict spam/not spam;
                          labels or target values predict house prices

  Unsupervised learning   Data without supplied   Group customers with
                          target labels           similar behaviour

  Reinforcement learning  Feedback or rewards     Train an agent to
                          from actions            improve a game-playing
                                                  strategy
  -----------------------------------------------------------------------

### Traditional ML and feature engineering

In many traditional ML workflows, people identify or construct useful
input features.

For example, to predict a house price, useful features might include: -
Location - Floor area - Number of bedrooms - Property age

The model learns how these features relate to the target price.

**Important nuance:** Traditional ML does not always require manual
feature engineering. The amount of human feature work depends on the
algorithm and problem.

### Remember

ML is one way to build AI: **learn patterns from data, then use those
patterns on new data.**

------------------------------------------------------------------------

## 3. Deep Learning (DL)

### Definition

**Deep Learning (DL)** is a subfield of Machine Learning that uses
neural networks with multiple layers to learn increasingly useful
representations from data.

The layers transform the input step by step. During training, the
network adjusts its weights so that its outputs better match the
training objective.

The phrase *deep* refers to the use of multiple layers; it does not mean
the system understands the world like a human brain.

### Real-world example: Recognising a cat in a photograph

A deep-learning image model can learn visual patterns from many labelled
images.

A simplified way to picture the layers:

``` text
       Photograph of a cat
                |
                v
        Early network layers
        edges, colours, textures
                |
                v
       Middle network layers
        shapes and patterns
                |
                v
        Later network layers
       parts such as ears / eyes
                |
                v
          Model prediction
             "Cat"
```

This is an intuition-building illustration. Real neural networks do not
necessarily learn these exact human-readable stages.

### Other examples

-   **Speech recognition:** Convert spoken audio into text.
-   **Image recognition:** Identify objects in photos.
-   **Translation:** Translate one language into another.
-   **Generative AI:** Power systems that generate text, images, audio,
    and other content.

### Traditional ML vs Deep Learning

  -----------------------------------------------------------------------
  Aspect                  Many traditional ML     Deep Learning
                          approaches              
  ----------------------- ----------------------- -----------------------
  Feature preparation     Often relies more on    Often learns
                          human-designed features representations from
                                                  raw or lightly
                                                  processed data

  Data needs              Can work well with      Often benefits from
                          smaller datasets,       large datasets
                          depending on the        
                          problem                 

  Compute                 Often less              Can require substantial
                          computationally         compute, especially for
                          expensive               large models

  Common uses             Tabular prediction,     Images, audio,
                          scoring, classification language, and complex
                                                  pattern learning
  -----------------------------------------------------------------------

These are general tendencies, not absolute rules. Deep learning is not
automatically better for every problem.

### Relationship

``` text
Artificial Intelligence
        |
        +-- Machine Learning
                 |
                 +-- Deep Learning
                         |
                         +-- Neural networks with many layers
```

### Remember

Deep Learning is **a type of Machine Learning**. It uses multi-layer
neural networks to learn patterns and representations.

------------------------------------------------------------------------

## 4. Generative Artificial Intelligence (Generative AI)

### Definition

**Generative AI** refers to AI systems that learn patterns from existing
data and use what they have learned to generate new content, such as
text, images, audio, video, or code.

The generated content is new output produced by the model; it is not
necessarily a perfect or factual copy of its training data.

### Real-world examples

  -----------------------------------------------------------------------
  Tool / application                  What it can generate
  ----------------------------------- -----------------------------------
  ChatGPT                             Answers, summaries, drafts,
                                      explanations, and code

  Midjourney                          Images from text prompts

  Suno                                Music and songs from prompts

  GitHub Copilot                      Code suggestions and completions

  Video generation systems            Short video clips from prompts or
                                      other inputs
  -----------------------------------------------------------------------

### Example: A writing assistant

Prompt:

``` text
Write a polite email asking my manager for leave tomorrow.
```

A generative AI model processes the prompt and generates a possible
email.

The model is generating content, rather than merely choosing one label
from a fixed list.

### Generative vs discriminative tasks

  -----------------------------------------------------------------------
  Task                    Example                 Main purpose
  ----------------------- ----------------------- -----------------------
  Discriminative /        Decide whether an email Predict a label or
  predictive              is spam                 value

  Generative              Draft a reply to an     Create new content
                          email                   
  -----------------------------------------------------------------------

The distinction is about the task being performed. Some systems can
combine both kinds of capability.

### How it relates to Deep Learning

Many modern generative AI systems are built using deep learning, but
**Generative AI and Deep Learning are not synonyms**: - Deep Learning
describes a family of model-building techniques. - Generative AI
describes what a system is designed to do: generate content.

### Remember

Generative AI **creates content** based on patterns learned during
training and the context provided at generation time.

------------------------------------------------------------------------

## 5. Large Language Models (LLMs)

### Definition

A **Large Language Model (LLM)** is a machine-learning model trained on
large amounts of text (and, in some systems, other data) to process and
generate language. Many modern LLMs are based on the Transformer
architecture.

A language model learns statistical and semantic patterns in sequences
of tokens. During generation, it repeatedly predicts likely next tokens
based on the context and its learned parameters.

An LLM can be used for tasks such as: - Answering questions -
Summarising documents - Drafting emails - Explaining code - Translating
text - Extracting structured information - Supporting tool-using AI
agents

### What is a token?

A **token** is a unit of text that a model processes. A token may be a
whole word, part of a word, punctuation, or another text unit. Tokens
are not always the same as words.

Example (illustrative only):

``` text
Text:      "I am learning AI."
Possible tokens: ["I", " am", " learning", " AI", "."]
```

The exact tokenisation depends on the model's tokenizer.

### How next-token generation works

A simplified illustration:

``` text
Input: "The capital of France is"
                 |
                 v
          Tokenise the input
                 |
                 v
        Process context with model
                 |
                 v
      Estimate next-token probabilities
                 |
                 v
       Select / sample a next token
                 |
                 v
       Add token to the context
                 |
                 +------ repeat ------+
```

For example, the model may assign a high probability to `Paris` as the
next token. It then continues generating subsequent tokens.

This is a simplified explanation. Modern LLMs use complex neural-network
computations, not a hand-written lookup table.

### What is a Transformer?

A **Transformer** is a neural-network architecture that uses attention
mechanisms to process relationships between tokens. It helps a model use
relevant context from different parts of an input sequence.

A key idea is **self-attention**: each token can be represented using
information from other tokens in the context.

Example:

``` text
"The animal didn't cross the road because it was tired."
```

To interpret `it`, the model needs to use context from the other words.
Attention mechanisms help the network represent such relationships.

### Important LLM concepts

  -----------------------------------------------------------------------
  Concept                             Meaning
  ----------------------------------- -----------------------------------
  Parameters                          Learned numerical values inside the
                                      model

  Training                            The process of adjusting model
                                      parameters using data and an
                                      objective

  Inference                           Using a trained model to produce an
                                      output

  Context window                      The amount of token context a model
                                      can consider in one interaction

  Prompt                              Instructions or input supplied to
                                      the model

  Hallucination                       An output that sounds plausible but
                                      is false, unsupported, or
                                      fabricated

  Embedding                           A numerical vector representation
                                      of content, useful for measuring
                                      semantic similarity and other tasks
  -----------------------------------------------------------------------

### LLM vs ChatGPT

These are not the same thing.

``` text
             ChatGPT application
                     |
          +----------+----------+
          |                     |
      User interface       Application logic
          |                     |
          +----------+----------+
                     |
                AI model(s)
                     |
             Generate responses
```

-   **LLM / model:** The underlying model that processes input and
    generates output.
-   **ChatGPT:** An application that provides a conversational interface
    and may use models, tools, memory, safety systems, and other
    services.

The exact models and features available in an application can change
over time.

### Limitations of LLMs

-   They can produce incorrect or fabricated information.
-   They may misunderstand ambiguous instructions.
-   Their knowledge may be incomplete or out of date.
-   They do not automatically know private or live information unless it
    is provided or made available through tools.
-   They can produce biased or unsafe outputs.

For important tasks, verify outputs and use appropriate checks.

### Remember

An LLM is a language-focused model that processes token sequences and
generates language based on learned patterns and the context it
receives.

------------------------------------------------------------------------

## 6. AI Agents

### Definition

An **AI agent** is a system that uses an AI model to interpret a goal,
decide what to do, and take actions---often by calling tools or
interacting with external systems---to make progress toward that goal.

An agent may observe results and decide on another action. This creates
a loop of reasoning, acting, and observing.

An agent is more than a model that simply returns a text response.
However, not every chatbot or LLM application is an agent.

### Real-world example: Travel-planning agent

Goal:

``` text
Plan a three-day trip to Bengaluru under ₹15,000.
```

A tool-enabled travel agent might:

1.  Interpret the budget, dates, and preferences.
2.  Search for transport options using a travel-search tool.
3.  Search for hotels using a hotel-search tool.
4.  Compare the options against the budget.
5.  Build an itinerary.
6.  Present the plan and ask for approval before making a booking.

The agent should not make purchases or bookings without the required
user authorisation.

### Basic agent architecture

``` text
                  User's goal
                      |
                      v
                AI model / LLM
                      |
               Decide next action
                      |
                      v
                 Tool selection
                      |
          +-----------+-----------+
          |           |           |
          v           v           v
       Search       Calculator   Database
          |           |           |
          +-----------+-----------+
                      |
                 Tool results
                      |
                      v
               AI model / LLM
                      |
             Evaluate the result
                      |
            +---------+---------+
            |                   |
        More work needed?       Done
            |                   |
            v                   v
        Choose next          Respond to
          action                user
```

This is a conceptual architecture. Real agents can have different
designs and may include approval steps, memory, planning, and
safeguards.

### Main components of an AI agent

  -----------------------------------------------------------------------
  Component               Responsibility          Example
  ----------------------- ----------------------- -----------------------
  Model                   Understands input and   An LLM
                          helps decide what to do 

  Instructions            Define the agent's      "Find options; don't
                          role, boundaries, and   book without approval"
                          task                    

  Tools                   Let the agent interact  Search, calculator,
                          with external systems   APIs

  State / memory          Keeps relevant          User's dates and budget
                          information across      
                          steps                   

  Orchestration           Controls the workflow   Decide, call tool,
                          and tool calls          inspect result

  Guardrails              Limit unsafe or         Require approval before
                          unauthorised actions    payment
  -----------------------------------------------------------------------

### Chatbot vs AI agent

  -----------------------------------------------------------------------
  Normal chatbot                      Tool-using AI agent
  ----------------------------------- -----------------------------------
  Primarily responds to messages      Can take actions toward a goal

  Usually returns an answer directly  May perform multiple steps

  May not use external tools          Can call tools when permitted

  Often one request → one response    Can use an action-and-observation
                                      loop
  -----------------------------------------------------------------------

A chatbot can also have tools, memory, and agent-like workflows. The
boundary is not always strict; what matters is the system's ability to
select and execute actions toward a goal.

### Example: Customer-support agent

A customer says:

``` text
Where is my order? My order number is 12345.
```

A basic chatbot might explain how to track an order.

A tool-enabled agent could: 1. Extract the order number. 2. Call the
order-status API. 3. Read the returned status. 4. Explain the latest
delivery information. 5. If the order is delayed, offer an allowed next
step.

The agent must only access information the user is authorised to see.

### Important: Human approval

An agent should not automatically perform every action it can
technically perform.

For sensitive or irreversible actions---such as sending an email,
purchasing an item, deleting data, or changing an account---it may need
to pause and ask for human approval.

### Remember

An AI agent uses a model plus tools and a controlled workflow to **take
actions toward a goal**, observe what happens, and decide what to do
next.

------------------------------------------------------------------------

## 7. How all six concepts connect

``` text
ARTIFICIAL INTELLIGENCE (AI)
|
+-- Rule-based systems, search, planning, and other approaches
|
+-- MACHINE LEARNING (ML)
    |
    +-- Traditional ML approaches
    |
    +-- DEEP LEARNING (DL)
         |
         +-- Many modern GENERATIVE AI systems
                |
                +-- LARGE LANGUAGE MODELS (LLMs)
                         |
                         +-- Can power AI applications
                         |
                         +-- Can be used inside AI AGENTS
                                  |
                                  +-- Tools
                                  +-- State / memory
                                  +-- Action loop
                                  +-- Guardrails
```

**Important distinctions:** - AI is the broad field. - ML is one
approach within AI. - DL is a type of ML. - Generative AI describes
systems that generate content; many modern examples use DL. - LLMs are
language-focused models, commonly used for generative tasks. - AI agents
are systems that use models and other components to pursue goals through
actions. An agent may use an LLM, but an LLM alone is not automatically
an agent.

------------------------------------------------------------------------

## 8. One practical example connecting everything

Imagine an online shopping company wants to improve its customer-support
service.

  -----------------------------------------------------------------------
  Concept                             How it could be used
  ----------------------------------- -----------------------------------
  AI                                  The overall goal of making customer
                                      support more intelligent

  ML                                  Predict which incoming support
                                      requests are urgent

  DL                                  Understand customer messages or
                                      analyse attached images

  Generative AI                       Draft a helpful response to a
                                      customer

  LLM                                 Interpret the customer's message
                                      and generate a natural-language
                                      response

  AI agent                            Look up an order using an
                                      authorised API, check its status,
                                      and prepare the next action
  -----------------------------------------------------------------------

These technologies can work together, but a real product does not
necessarily need all of them.

------------------------------------------------------------------------

## 9. Quick revision questions

Try answering these without looking at the notes.

1.  Is every ML system an AI system? Is every AI system an ML system?
2.  What is the main difference between traditional ML and Deep
    Learning?
3.  Is Generative AI the same thing as Deep Learning? Explain.
4.  What is a token? Is one token always equal to one word?
5.  What is the difference between an LLM and ChatGPT?
6.  Why does an AI agent need tools?
7.  What is the difference between a chatbot that answers a question and
    an agent that completes a task?
8.  Why might an agent need human approval before taking an action?

### Mini practical exercise

Consider this request:

``` text
Find three affordable laptops for programming,
compare their specifications, and prepare a recommendation.
Do not purchase anything.
```

Identify: - What the LLM would understand or generate. - Which tools the
agent might use. - What information it should keep in its state. - Where
human approval would be required.

------------------------------------------------------------------------

## 10. Suggested learning order

For your Agentic AI journey, learn these concepts in this order:

1.  AI, ML, and Deep Learning --- understand the overall landscape.
2.  Generative AI --- understand content generation.
3.  LLMs --- learn tokens, prompts, context windows, embeddings, and
    transformers.
4.  Tool calling --- learn how a model can request actions from external
    functions or APIs.
5.  AI agents --- learn the action-and-observation loop, state,
    planning, and guardrails.
6.  RAG and agent frameworks --- learn how to connect models to external
    knowledge and build more reliable workflows.

**Learning principle:** Understand the concept, implement a small
example in Python, review the result, and then move to the next topic.
