# Day 6 -- Personal AI Assistant

## 1. Project goal

Build a command-line personal AI assistant using Python and the Groq
API. It can answer general questions, choose from available Python
tools, execute them, return their results to the LLM, and maintain
conversation history while the program runs.

The LLM interprets the request and selects a tool. The Python
application executes the function. The LLM does not directly execute
Python functions.

## 2. Project structure

``` text
agentic-ai/
└── day-06/
    ├── tools/
    │   ├── calculator.py
    │   ├── datetime_tool.py
    │   └── text_tools.py
    ├── assistant.py
    └── README.md
```

  -----------------------------------------------------------------------
  File                                Responsibility
  ----------------------------------- -----------------------------------
  `calculator.py`                     Addition, subtraction,
                                      multiplication and division

  `datetime_tool.py`                  Current date and time

  `text_tools.py`                     Word and character counts

  `assistant.py`                      Groq connection, tool definitions,
                                      execution and conversation history
  -----------------------------------------------------------------------

## 3. Architecture

``` text
User
  |
  v
Python CLI application
  |  Sends conversation history + tool schemas
  v
Groq LLM
  |-- Direct answer --------------------------> User
  |
  +-- Tool-call request
         |
         v
     Python application
         |
     Parse JSON arguments
         |
     Look up function in registry
         |
     Execute Python function
         |
     Send result with tool_call_id
         |
         v
       Groq LLM
         |
     Final answer
         |
         v
        User
```

**Responsibility split:** The LLM chooses; Python executes; the LLM
communicates the result.

## 4. The seven tools

### Calculator

``` python
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a / b
```

The division function checks for zero and returns a message. It does not
raise an exception in this case.

### Date and time

``` python
from datetime import datetime

def get_current_datetime():
    current_time = datetime.now()
    return current_time.strftime("%d %B %Y, %I:%M %p")
```

### Text utilities

``` python
def count_words(text):
    return len(text.split())

def count_characters(text):
    return len(text)
```

`split()` separates words using whitespace. `len()` counts the resulting
items or characters. Character count includes spaces.

## 5. Tool schema vs. implementation

The Python implementation contains the real function:

``` python
def add(a, b):
    return a + b
```

The schema describes that function to the LLM:

``` python
{
    "type": "function",
    "function": {
        "name": "add",
        "description": "Add two numbers.",
        "parameters": {
            "type": "object",
            "properties": {
                "a": {"type": "number"},
                "b": {"type": "number"}
            },
            "required": ["a", "b"]
        }
    }
}
```

The schema describes the name, purpose, arguments, types and required
fields. It does not implement or execute the function.

## 6. Function registry

``` python
available_functions = {
    "add": add,
    "subtract": subtract,
    "multiply": multiply,
    "divide": divide,
    "get_current_datetime": get_current_datetime,
    "count_words": count_words,
    "count_characters": count_characters,
}
```

This dictionary maps function names to Python function objects. It
allows the application to look up and execute a function dynamically.

## 7. Dynamic function execution

``` python
def execute_tool(function_name, arguments):
    try:
        function_to_call = available_functions[function_name]
        return function_to_call(**arguments)

    except KeyError:
        return "Error: Function not found!"

    except TypeError:
        return "Error: Invalid function arguments!"

    except Exception:
        return "Error: Something unexpected happened!"
```

### Understanding `**arguments`

If parsed arguments are:

``` python
arguments = {"a": 10, "b": 20}
```

then:

``` python
function_to_call(**arguments)
```

is equivalent to:

``` python
function_to_call(a=10, b=20)
```

The dictionary keys must match the function's parameter names.

### Exception handling

  Exception     Meaning here
  ------------- ---------------------------------------------------
  `KeyError`    Function name is not in the registry
  `TypeError`   Function call has unsuitable or missing arguments
  `Exception`   Fallback for other unexpected execution errors

Handle specific exceptions before the generic `Exception` handler.

**`return` vs. `raise`:** `return` sends a value back to the caller.
`raise` generates an exception. The zero-division check in this
project's `divide()` returns a string, so it does not trigger an
exception handler.

## 8. JSON argument parsing

The LLM supplies tool arguments as JSON text. Parse it before passing
the values to a Python function:

``` python
arguments = json.loads(tool.function.arguments)
```

For example, the JSON text:

``` json
{"a": 10, "b": 20}
```

becomes a Python dictionary:

``` python
{"a": 10, "b": 20}
```

Malformed JSON can raise `json.JSONDecodeError`. The tool-call loop
handles that parsing error:

``` python
try:
    function_name = tool.function.name
    arguments = json.loads(tool.function.arguments)
    result = execute_tool(function_name, arguments)

except json.JSONDecodeError:
    result = "Error: Invalid JSON arguments!"
```

`execute_tool()` handles function lookup and execution errors; the outer
block handles JSON parsing errors.

## 9. Tool-call cycle

1.  User enters a request.
2.  The application sends conversation history and tool schemas to the
    LLM.
3.  The LLM answers directly or requests one or more tools.
4.  The application reads the function name and arguments.
5.  It parses the JSON arguments.
6.  It executes the matching Python function.
7.  It sends the result back as a tool message.
8.  The LLM uses the result to produce a response.

The assistant's tool-call message is added to history:

``` python
messages.append(message)
```

The tool result is added as:

``` python
messages.append({
    "role": "tool",
    "tool_call_id": tool.id,
    "content": str(result)
})
```

`tool_call_id` links the result to the specific tool call that requested
it. This matters when multiple tools are called. The result is converted
to a string because the tool message content is text.

## 10. Why two loops?

``` python
while message.tool_calls:
    messages.append(message)

    for tool in message.tool_calls:
        # Parse arguments and execute each requested tool
        ...
```

-   The `for` loop processes every tool call in the current LLM
    response.
-   The `while` loop supports multiple rounds. After sending tool
    results, the application calls the LLM again. It may request another
    tool or return a final answer.

## 11. `tool_choice="auto"`

``` python
tool_choice="auto"
```

This allows the LLM to decide whether to call a tool or answer directly.

-   "Add 10 and 20" may require a calculator tool.
-   "What is Python?" can be answered directly.

`tool_choice="required"` requires a tool call, so it is not suitable
when direct answers are also allowed.

## 12. Conversation roles and history

The project uses these roles:

  Role          Purpose
  ------------- --------------------------------------------------
  `system`      Sets assistant behaviour and instructions
  `user`        Contains the user's message
  `assistant`   Contains the LLM's response or tool-call request
  `tool`        Contains the result returned by Python

The system message is initialized at the start:

``` python
messages = [
    {
        "role": "system",
        "content": "You are a helpful personal AI assistant."
    }
]
```

Each user message is appended:

``` python
messages.append({
    "role": "user",
    "content": user_input
})
```

The same `messages` list is maintained outside the continuous input
loop. This lets later requests include earlier context.

**Conversation history is not permanent memory.** In this project,
history stays in the `messages` list while the program is running. It is
not saved across separate runs. Because the full history is sent
repeatedly, the LLM may refer to or repeat earlier results. This is
expected with the current design.

## 13. System prompt

The system prompt guides the assistant to:

-   Give clear and simple answers.
-   Keep responses concise unless more detail is requested.
-   Use available tools when appropriate.
-   Never invent tool execution results.
-   Maintain context throughout the conversation.

A system prompt guides model behaviour; it does not replace Python-side
validation or execution.

## 14. API key configuration

``` python
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY is missing. Check your .env file.")

client = Groq(api_key=api_key)
```

-   `load_dotenv()` loads environment variables from `.env`.
-   `os.getenv()` reads the requested variable.
-   Validation gives a clear error if the key is missing.
-   Keep the API key private. Do not commit `.env` to Git.

The `.gitignore` file should exclude `.env` and `.venv/`.

## 15. Continuous conversation loop

``` python
while True:
    user_input = input("You: ").strip()

    if user_input.lower().rstrip(".!") == "exit":
        print("Assistant: Goodbye!")
        break

    if not user_input:
        print("Please enter a question.")
        continue
```

-   `strip()` removes leading and trailing whitespace.
-   `break` ends the loop.
-   `continue` skips the current iteration when input is empty.
-   The same conversation history is reused for each request.

## 16. Testing checklist

  -----------------------------------------------------------------------
  Test                    Input                   Expected behaviour
  ----------------------- ----------------------- -----------------------
  Addition                Add 250 and 350         600

  Subtraction             Subtract 100 from 500   400

  Multiplication          Multiply 25 by 4        100

  Division                Divide 100 by 5         20

  Zero division           Divide 10 by 0          Explains division by
                                                  zero is undefined

  Date/time               What is the current     Uses date/time tool
                          date and time?          

  Word count              Count words in "Python  5
                          is easy to learn"       

  Character count         Count characters in     11
                          "Hello World"           

  General question        What is Python?         Direct answer

  Multi-step              Add 20 and 30, then     250
                          multiply the result by  
                          5                       

  Follow-up               Multiply that result by 500
                          2                       

  Exit                    exit                    Says goodbye and exits
  -----------------------------------------------------------------------

A natural-language answer alone does not prove that a tool ran. To
verify execution, temporarily add this inside `execute_tool()`:

``` python
print(f"Executing tool: {function_name}")
```

Remove the debug print after testing.

## 17. Common mistakes

  -----------------------------------------------------------------------
  Mistake                             Lesson
  ----------------------------------- -----------------------------------
  Printing the whole response object  Print `message.content` for the
                                      final text

  Recreating `messages` inside the    Keep it outside the loop to
  input loop                          preserve context

  Using `tool_choice="required"` for  Use `auto` when direct answers are
  every request                       allowed

  Not appending the assistant         Keep the tool-call request in
  tool-call message                   history

  Omitting `tool_call_id`             Link each result to its request

  Passing JSON text directly to a     Parse it with `json.loads()`
  function                            

  Not unpacking the argument          Use `**arguments` when keys match
  dictionary                          parameter names

  Catching every error with one broad Handle expected errors specifically
  handler                             

  Assuming a polite answer proves a   Verify with temporary logging
  tool ran                            
  -----------------------------------------------------------------------

## 18. Key concepts to remember

1.  The LLM decides which tool is appropriate; Python executes it.
2.  A schema describes a function to the LLM; it is not the
    implementation.
3.  A registry maps names to Python functions.
4.  `json.loads()` converts JSON text into Python data.
5.  `**arguments` unpacks a dictionary into keyword arguments.
6.  `tool_call_id` connects a result to its request.
7.  `for` handles multiple tools in one response; `while` handles
    multiple rounds.
8.  `tool_choice="auto"` permits a tool call or a direct answer.
9.  The `messages` list maintains history during the running process.
10. This project does not implement persistent memory across runs.
11. `return` gives a value back; `raise` generates an exception.
12. Specific exception handlers should precede a generic `Exception`
    handler.

## 19. Revision questions

Try answering without looking at the notes.

1.  What is the difference between the LLM and the Python application?
2.  Why do we need a tool schema?
3.  What is the purpose of `available_functions`?
4.  What does `json.loads()` do?
5.  What does `function_to_call(**arguments)` mean?
6.  Why append the assistant message containing tool calls?
7.  What is the purpose of `tool_call_id`?
8.  What is the difference between the `for` and `while` loops?
9.  What does `tool_choice="auto"` allow?
10. What is the purpose of the system message?
11. Why is `messages` created outside the main input loop?
12. Does this project preserve memory after the program exits?
13. What is the difference between `return` and `raise`?
14. Which exception is raised when JSON parsing fails?
15. Why should specific exception handlers come before
    `except Exception`?

## 20. Day 6 completion summary

You have practised:

-   Connecting a Python application to an LLM API.
-   Defining tools with schemas.
-   Registering and dynamically executing Python functions.
-   Parsing JSON arguments.
-   Handling errors.
-   Returning tool results to the LLM.
-   Supporting multiple tool calls and rounds.
-   Maintaining conversation history.
-   Building a command-line assistant.

**Day 6 outcome:** A working CLI personal assistant that answers general
questions and uses seven Python tools through LLM function calling.
