# Day 3 — LLM APIs and Your First AI Applications

## 1. What is an API?

**API** stands for **Application Programming Interface**. It is a way for two software applications to communicate.

Think of a restaurant: you place an order, the waiter carries it to the kitchen, and brings the result back. In software, an API provides the communication interface between an application and a service.

**An API is not a database.** It is an interface through which an application can request or send information.

## 2. What is an LLM API?

An LLM API allows your application to send a prompt to a language model and receive its generated response.

```text
Python application
       |
       | prompt + API request
       v
    LLM API
       |
       v
 Language model
       |
       | generated response
       v
Python application
```

You can build an AI-powered application without running the language model on your own computer.

## 3. API keys and authentication

An **API key** is a credential used to identify and authenticate your application.

Treat it like a password:
- Never share it publicly.
- Never push it to GitHub.
- Avoid hard-coding it in source files.
- Store it in an environment variable, commonly loaded from a local `.env` file.

Example `.env`:

```env
GROQ_API_KEY=your_api_key_here
```

Example `.gitignore` entries:

```gitignore
.env
.env.*
.venv/
venv/
__pycache__/
*.pyc
```

Keep your real `.env` file on your computer. Never share your real API key in chat, screenshots, or public repositories.

## 4. System prompts and user prompts

Chat requests can contain messages with different roles:

- **System:** Instructions about how the assistant should behave.
- **User:** The request or question from the user.
- **Assistant:** The model's response.

Example:

```python
messages = [
    {"role": "system", "content": "You are a helpful Python tutor. Explain concepts simply."},
    {"role": "user", "content": "What is a Python function?"}
]
```

The system message guides behaviour; the user message supplies the task.

## 5. Connecting Python to Groq

For these exercises, you used Groq's Python SDK.

Install the packages in your virtual environment:

```powershell
pip install groq python-dotenv
```

Load the API key and create a client:

```python
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("Groq API key not found!")

client = Groq(api_key=api_key)
```

- `load_dotenv()` loads values from the local `.env` file.
- `os.getenv("GROQ_API_KEY")` reads the environment variable.
- The `if not api_key` check prevents the program continuing without a key.
- `Groq(api_key=api_key)` creates a client for making requests.

## 6. Sending a chat-completion request

This example uses the model you tested:

```python
response = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
        {"role": "system", "content": "You are a helpful Python tutor."},
        {"role": "user", "content": "What is a Python function? Explain in one line."}
    ]
)

print(response.choices[0].message.content)
```

Important request fields:
- `model`: The model you want the API to use.
- `messages`: The messages sent to the model.
- `role`: Identifies who the message belongs to.
- `content`: Contains the instruction or text.

**Model availability can change.** If this model is no longer available on your Groq account, check Groq's current model list and choose a supported model.

## 7. Understanding the API response

You accessed these fields:

```python
response.choices[0].message.content
response.model
response.choices[0].finish_reason

response.usage.prompt_tokens
response.usage.completion_tokens
response.usage.total_tokens
```

| Field | Meaning |
|---|---|
| `response.choices[0].message.content` | Generated assistant response |
| `response.model` | Model used for the request |
| `response.choices[0].finish_reason` | Why generation stopped |
| `response.usage.prompt_tokens` | Tokens used by the input |
| `response.usage.completion_tokens` | Tokens generated in the response |
| `response.usage.total_tokens` | Total input and output tokens reported |

## 8. Project 1 — Basic chatbot

File: `basic_chatbot.py`

You built a command-line chatbot that:
1. Accepts user input.
2. Exits when the user enters `exit` or `quit`.
3. Handles empty input using `.strip()`.
4. Sends the latest user message to Groq.
5. Prints the model's response.

Core loop pattern:

```python
while True:
    user_input = input("You: ").strip()

    if user_input.lower() in ["exit", "quit"]:
        print("Goodbye!")
        break

    if not user_input:
        print("Please enter a message.")
        continue

    # Send the user input to the LLM API
    # Print the generated response
```

**Current limitation:** The chatbot sends only the latest user message. It does not retain earlier messages as conversation history. Conversation history and memory will be covered later.

## 9. Project 2 — AI text assistant

File: `ai_text_assistant.py`

You built a menu-driven assistant with these options:
1. Summarise text
2. Explain a concept
3. Correct grammar
4. Ask a question
5. Exit

You stored the system prompts in a dictionary:

```python
system_prompts = {
    "1": "Summarise the provided text into simple, concise points.",
    "2": "Explain concepts using beginner-friendly language and examples.",
    "3": "Correct grammatical mistakes without changing the original meaning.",
    "4": "Answer questions clearly and accurately."
}
```

The program displays the menu with `print_options()`, reads and validates the choice, exits on `"5"`, checks for blank task input, selects the relevant system prompt, sends the prompt and user input to the model, and displays the response.

Remember: `input()` returns a string, so compare choices with `"1"`, `"2"`, and so on.

After validating the choice and handling exit, you can select the prompt directly:

```python
system_prompt = system_prompts[user_selected]
```

This avoids writing a separate `match-case` branch for every valid choice.

## 10. Basic error-handling awareness

An API request can fail because of:
- An invalid or missing API key.
- A network problem.
- A provider rate limit.
- An unsupported model name.
- A malformed request.

For now, the key idea is that API calls can fail and real applications should handle failures gracefully. You chose to revisit practical error handling when integrating tools and building agents.

## 11. Day 3 recap

You learned and practised:
- What APIs are and how applications communicate through them.
- What an LLM API does.
- Why API keys are required and how to protect them.
- The difference between system and user messages.
- Loading an API key from `.env`.
- Creating a Groq client in Python.
- Sending a chat-completion request.
- Reading generated text and token-usage fields.
- Building a command-line chatbot.
- Building a menu-driven AI text assistant.

You chose Groq for these exercises because it offered a developer access option suitable for getting started. Free access, rate limits, available models, and terms can change.

## 12. Revision questions

Try answering these without looking at the notes:

1. What is an API? How is it different from a database?
2. What does an LLM API allow a Python application to do?
3. Why should an API key not be hard-coded or pushed to GitHub?
4. What is the difference between a system message and a user message?
5. What does `load_dotenv()` do?
6. What does `os.getenv("GROQ_API_KEY")` return?
7. What is the purpose of `client.chat.completions.create()`?
8. How do you access the text generated by the model?
9. What is the difference between prompt tokens and completion tokens?
10. Why does your current basic chatbot not remember earlier turns?

## 13. Git checkpoint

Save this file as:

```text
agentic-ai/notes/03-llm-apis.md
```

Keep your Day 3 Python files here:

```text
agentic-ai/day-03/basic_chatbot.py
agentic-ai/day-03/ai_text_assistant.py
```

Before committing, verify that `.env` and `.venv/` are ignored by Git. Never commit your API key.
