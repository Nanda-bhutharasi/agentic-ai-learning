# Day 5 – Function Calling & Tool Calling

## Learning goals

By the end of this lesson, you should be able to:

- Explain why an LLM uses tools to access capabilities implemented by an application.
- Distinguish a tool definition from its Python implementation.
- Describe tools using schemas.
- Explain `tool_choice="auto"`, `"required"`, and `"none"`.
- Read tool calls, parse JSON arguments, and execute Python functions dynamically.
- Return tool results using the matching `tool_call_id`.
- Process multiple tool calls and repeated tool-calling rounds.
- Handle common execution errors.
- Accept dynamic user input.

---

## 1. What is function calling?

Function calling (also called tool calling) allows an LLM to request that an application execute a function or tool.

An LLM can understand a request such as:

```text
What is 125 multiplied by 8?
```

It can decide that multiplication is needed, but it does not directly execute your local Python function. Your application receives the request and executes the actual function:

```python
def multiply(a, b):
    return a * b
```

The result is then sent back to the LLM, which can prepare a natural-language response.

**Responsibilities:**

- **LLM:** Understands the request and decides which tool to request.
- **Python application:** Executes the requested function.
- **Tool result:** Contains the output returned by Python.
- **LLM:** Uses the result to produce the final response.

Function calling connects the LLM's language understanding with capabilities implemented by your application.

---

## 2. Tool definition vs Python function

These are related, but they are not the same.

### Python function

A Python function contains the actual implementation:

```python
def add(a, b):
    return a + b
```

Python executes this function and calculates the result.

### Tool definition

A tool definition describes the function to the LLM. It tells the model:

- The function's name.
- What the function does.
- Which arguments it accepts.
- Which arguments are required.
- The expected argument types.

The LLM uses this information to decide whether to request the function and what arguments to provide.

**Remember:** The Python function performs the work. The tool definition describes the available capability to the LLM.

---

## 3. Understanding the tool schema

A tool schema is a structured description of a tool sent to the model with the API request.

Example:

```python
tools = [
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
]
```

### Important fields

| Field | Meaning |
|---|---|
| `type` | Identifies this as a function tool. |
| `name` | Name of the function the model can request. |
| `description` | Explains what the function does. |
| `parameters` | Defines the structure of the input arguments. |
| `type: object` | Says the arguments are supplied as an object. |
| `properties` | Lists the arguments and their types. |
| `required` | Lists arguments that must be provided. |

In this example, the model is told that `add` accepts two required numeric arguments: `a` and `b`.

### Why does the description matter?

A clear description helps the model choose the right tool. For example:

- Clear: `"Multiply two numbers."`
- Vague: `"Performs an operation."`

A schema guides the model, but it does not replace validation in your application. Model-generated arguments should not be treated as automatically trustworthy.

---

## 4. Tool choice: `auto`, `required`, and `none`

The `tool_choice` parameter controls whether the model may request tools.

### `tool_choice="auto"`

The model decides whether a tool is needed.

```python
response = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=messages,
    tools=tools,
    tool_choice="auto"
)
```

Examples:

- User: `Calculate 20 + 10.` The model can request the addition tool.
- User: `What is Python?` The model can answer directly without requesting a calculator tool.

This is useful for a general-purpose assistant because not every request needs a tool.

### `tool_choice="required"`

The model must request at least one tool call. It does **not** mean that it must call every tool in the list.

### `tool_choice="none"`

The model is not allowed to request a tool in that API response.

| Setting | Behaviour |
|---|---|
| `auto` | Model decides whether to request a tool. |
| `required` | Model must request at least one tool. |
| `none` | Tool calls are disabled for that response. |

For our interactive calculator, `auto` is appropriate because users may enter calculations or ordinary questions.

---

## 5. Reading a tool call from the API response

After sending the user message and tool definitions, extract the assistant message:

```python
message = response.choices[0].message
```

The message may contain normal text in `message.content`, tool requests in `message.tool_calls`, or neither/both depending on the response.

Check whether the model requested tools:

```python
if message.tool_calls:
    print("The model requested a tool.")
else:
    print("The model did not request a tool.")
```

A tool call contains information such as a tool-call ID, the requested function name, and its arguments.

Extract the function name:

```python
function_name = tool_call.function.name
```

Extract the arguments:

```python
arguments = json.loads(tool_call.function.arguments)
```

---

## 6. Understanding `json.loads()`

The function arguments returned by the API are represented as JSON text.

For example:

```python
'{"a": 10, "b": 20}'
```

This is a string containing JSON, not yet a Python dictionary.

Use `json.loads()` to parse it:

```python
import json

arguments_text = '{"a": 10, "b": 20}'
arguments = json.loads(arguments_text)

print(arguments)
print(type(arguments))
```

Output:

```text
{'a': 10, 'b': 20}
<class 'dict'>
```

### `json.loads()` vs `json.dumps()`

| Function | Purpose |
|---|---|
| `json.loads()` | Converts JSON text into a Python object. |
| `json.dumps()` | Converts a Python object into JSON text. |

We use `json.loads()` because the tool arguments arrive as JSON text and we need to work with them in Python.

---

## 7. What is a tool registry?

A tool registry is a Python dictionary mapping function names to their actual Python functions.

```python
available_functions = {
    "add": add,
    "subtract": subtract,
    "multiply": multiply,
    "divide": divide
}
```

The function names are dictionary keys; the values are references to Python functions.

If the model requests `"multiply"`, retrieve the function dynamically:

```python
function_name = "multiply"
function_to_call = available_functions[function_name]
```

Without a registry, you might write many `if` and `elif` conditions to select each function. A registry keeps the execution code easier to extend. A new tool still needs both a suitable tool definition and a registered implementation.

---

## 8. Understanding `**arguments`

After retrieving the function, we pass the arguments to it:

```python
result = function_to_call(**arguments)
```

The `**` operator unpacks a dictionary into keyword arguments.

Example:

```python
arguments = {
    "a": 10,
    "b": 20
}

add(**arguments)
```

This is equivalent to:

```python
add(a=10, b=20)
```

The function receives `a=10` and `b=20`, and returns `30`.

### Complete execution sequence

```python
function_name = tool_call.function.name

arguments = json.loads(
    tool_call.function.arguments
)

function_to_call = available_functions[function_name]

result = function_to_call(**arguments)
```

In simple terms:

1. Read the requested function name.
2. Parse JSON arguments into a Python dictionary.
3. Find the function in the registry.
4. Unpack the dictionary and execute the function.
5. Store the returned value in `result`.

---

## 9. Sending the tool result back to the LLM

Executing the Python function is not the end of the process. The LLM needs the result so it can prepare the final answer.

Append a tool message:

```python
messages.append({
    "role": "tool",
    "tool_call_id": tool_call.id,
    "content": str(result)
})
```

### Explanation

| Field | Purpose |
|---|---|
| `role: "tool"` | Identifies the message as a tool result. |
| `tool_call_id` | Connects the result to the corresponding tool request. |
| `content` | Contains the result returned by Python. |

### Why is `tool_call_id` important?

A model may request multiple tools. Each request has its own ID. The result must refer to the correct request so the API can associate each tool response with the call that produced it.

### Why use `str(result)`?

The tool message content is sent as text. Converting the result to a string provides a simple text representation. For example, integer `30` becomes `"30"`.

### Preserve the assistant tool-call message

Before adding tool results, append the assistant message containing the tool requests:

```python
messages.append(message)
```

This preserves the sequence:

1. User asks a question.
2. Assistant requests a tool.
3. Tool returns a result.
4. Assistant receives the result and responds.

The conversation history must contain the tool request and its matching result.

---

## 10. Multiple tool calls with a `for` loop

A model can request more than one tool in a single response.

Example:

```text
Calculate 20 + 10 and 50 multiplied by 5.
```

It may request:

- `add(a=20, b=10)`
- `multiply(a=50, b=5)`

Process each tool call using a `for` loop:

```python
for tool_call in message.tool_calls:

    function_name = tool_call.function.name

    arguments = json.loads(
        tool_call.function.arguments
    )

    function_to_call = available_functions[function_name]

    result = function_to_call(**arguments)

    messages.append({
        "role": "tool",
        "tool_call_id": tool_call.id,
        "content": str(result)
    })
```

The loop processes every tool call present in the current assistant message.

A `for` loop alone does not handle a new tool request that arrives after the next API call. That is why we also use a `while` loop.

---

## 11. Why do we need a `while` loop?

Sometimes the model requests tools over multiple API rounds.

Example:

1. The model requests addition.
2. Python performs addition.
3. The result is sent back.
4. The model requests multiplication in another response.
5. Python performs multiplication.
6. The result is sent back.
7. The model produces its final answer.

A `while` loop continues while the latest assistant message contains tool calls:

```python
while message.tool_calls:

    messages.append(message)

    for tool_call in message.tool_calls:
        # Extract function and arguments.
        # Execute the function.
        # Append the tool result.
        pass

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=messages,
        tools=tools,
        tool_choice="auto"
    )

    message = response.choices[0].message

print("Final Answer:", message.content)
```

The loop stops when the latest assistant message has no tool calls.

### `for` loop vs `while` loop

| Loop | Responsibility |
|---|---|
| `for` | Processes each tool call in the current response. |
| `while` | Repeats API rounds while the model continues requesting tools. |

**Remember:** `for` handles multiple tool calls in one response. `while` handles repeated rounds of tool calling.

---

## 12. Error handling during tool execution

Tool execution can fail. We should handle common Python errors so the application can report useful messages.

### A. `KeyError`

A `KeyError` occurs when a dictionary key does not exist.

```python
available_functions["power"]
```

If `power` is not registered, Python raises `KeyError`.

### B. `TypeError`

A `TypeError` can occur when a function receives incorrect arguments.

```python
multiply(a=25)
```

If `multiply()` requires both `a` and `b`, Python raises `TypeError` because `b` is missing.

### C. `ZeroDivisionError`

A `ZeroDivisionError` occurs when Python attempts to divide a number by zero:

```python
100 / 0
```

Our calculator's `divide()` function already checks for zero:

```python
def divide(a, b):
    if b == 0:
        return "Cannot divide by zero"

    return a / b
```

Therefore, this function normally handles the zero case itself instead of raising `ZeroDivisionError`.

### Basic exception-handling pattern

```python
try:
    function_to_call = available_functions[function_name]
    result = function_to_call(**arguments)

except KeyError:
    result = "Error: Function not found!"

except TypeError:
    result = "Error: Invalid function arguments!"

except ZeroDivisionError:
    result = "Error: Cannot divide by zero!"
```

### Why assign `result` inside each exception block?

If a `KeyError` occurs before `result` is assigned, trying to send `str(result)` later causes another error because `result` does not exist.

Assigning an error message in each exception block ensures a result is available to send back.

### Limitations of this basic handling

This example handles selected errors during registry lookup and function execution. It does not handle every possible failure.

For example, malformed JSON can raise `json.JSONDecodeError` at:

```python
arguments = json.loads(tool_call.function.arguments)
```

That line is outside the `try` block in the simple implementation. API requests can also fail because of network, authentication, rate-limit, or provider errors. These require additional handling when hardening the application.

---

## 13. Accepting dynamic user input

Initially, the calculator question was hardcoded:

```python
user_question = "What is 20 + 10?"
```

The user could not enter a new question without editing the program.

We changed it to:

```python
user_question = input("You: ").strip()
```

- `input()` waits for the user to type something and returns the entered value as a string.
- `strip()` removes whitespace from the beginning and end of the string.

We also check for empty input:

```python
if not user_question:
    print("Please enter a question.")
    exit()
```

Then add the question to the conversation:

```python
messages = [
    {
        "role": "user",
        "content": user_question
    }
]
```

Now the calculator can accept a different question every time it runs.

### Why use `tool_choice="auto"`?

The user may enter a calculation or a general question:

- For a calculation, the model can request a calculator tool.
- For a general question, the model can answer directly.

This is why `auto` is useful in our interactive calculator.

---

## 14. Complete tool-calling workflow

```text
                  USER
                    |
                    v
             Enters a question
                    |
                    v
             Python sends the
             question and tools
                to the LLM
                    |
                    v
             LLM processes it
                    |
                    v
              Tool required?
                /       \
              No         Yes
              |           |
              v           v
        Direct answer   Tool request
              |           |
              |           v
              |      Extract function
              |      name and arguments
              |           |
              |           v
              |      Parse JSON using
              |       json.loads()
              |           |
              |           v
              |      Find function in
              |       tool registry
              |           |
              |           v
              |      Execute Python
              |        function
              |           |
              |           v
              |      Send tool result
              |        back to LLM
              |           |
              |           v
              |      More tool calls?
              |        /       \
              |      Yes        No
              |       |          |
              |       v          |
              |    Repeat       |
              |    process      |
              |       |          |
              +-------+----------+
                      |
                      v
                 Final answer
                      |
                      v
                     USER
```

---

## 15. Day 5 practical implementation

You created these files:

```text
agentic-ai/
└── day-05/
    ├── calculator_tool.py
    ├── ai_calculator.py
    ├── error_handling.py
    ├── multiple_tool_calls.py
    └── dynamic_user_input.py
```

### File 1: `calculator_tool.py`

**Purpose:** Create reusable calculator functions.

You implemented:

- `add(a, b)`
- `subtract(a, b)`
- `multiply(a, b)`
- `divide(a, b)`

This separated the actual Python functionality from the LLM integration.

### File 2: `ai_calculator.py`

**Purpose:** Connect the Groq LLM with Python calculator functions.

You practised:

- Defining tool schemas.
- Creating a tool registry.
- Sending tools to the LLM.
- Extracting a tool call.
- Parsing arguments.
- Executing a Python function.
- Returning the result to the LLM.
- Displaying the final answer.

### File 3: `error_handling.py`

**Purpose:** Understand and handle errors during tool execution.

You practised:

- `KeyError`
- `TypeError`
- `ZeroDivisionError`
- `try` and `except`
- Returning error messages from a reusable `execute_tool()` function.

### File 4: `multiple_tool_calls.py`

**Purpose:** Process multiple tool calls and repeated tool-calling rounds.

You practised:

- Processing multiple tool calls with a `for` loop.
- Repeating API calls with a `while` loop.
- Maintaining conversation history.
- Sending each result with its matching `tool_call_id`.

### File 5: `dynamic_user_input.py`

**Purpose:** Make the calculator interactive.

You practised:

- Accepting input with `input()`.
- Removing extra whitespace with `strip()`.
- Rejecting empty input.
- Using `tool_choice="auto"`.
- Combining dynamic input, tool calling, multiple tool calls, and basic error handling.

### Tests completed

| Input | Expected result |
|---|---:|
| `Add 100 and 250` | 350 |
| `Multiply 45 by 12` | 540 |
| `Calculate 100 + 50 and 20 * 5` | 150 and 100 |
| `What is Python?` | Direct LLM response without a calculator tool |

You confirmed that all four tests passed.

---

## 16. Important concepts at a glance

| Concept | Remember |
|---|---|
| Function calling | Lets an LLM request application-side functions. |
| Tool definition | Describes a function to the LLM. |
| Python function | Contains the actual implementation. |
| Tool schema | Defines function name, description, and parameters. |
| Tool registry | Maps function names to Python functions. |
| `tool_choice="auto"` | Model decides whether to request a tool. |
| `tool_choice="required"` | Model must request at least one tool. |
| `tool_choice="none"` | Tool calling is disabled for that response. |
| `json.loads()` | Converts JSON text into a Python object. |
| `**arguments` | Unpacks a dictionary into keyword arguments. |
| `tool_call_id` | Connects a tool result to its request. |
| `for` loop | Processes tool calls in one response. |
| `while` loop | Handles repeated tool-calling rounds. |
| `try` / `except` | Handles selected runtime errors. |
| `input()` | Accepts input from the user. |

---

## 17. Revision questions

Try answering these without looking at the explanations above.

1. What is function calling, and why is it useful?
2. Does the LLM execute our local Python function directly?
3. What is the difference between a tool definition and a Python function?
4. What information does a tool schema contain?
5. What is the difference between `auto`, `required`, and `none`?
6. What is a tool registry? Why do we use one?
7. What does `json.loads()` do?
8. What is the difference between `json.loads()` and `json.dumps()`?
9. Explain `function_to_call(**arguments)`.
10. Why do we append the assistant's tool-call message to `messages`?
11. Why must the tool result contain the matching `tool_call_id`?
12. Why do we send the function result back to the LLM?
13. What is the difference between the `for` loop and the `while` loop?
14. When can a `KeyError` occur?
15. When can a `TypeError` occur?
16. Why might `ZeroDivisionError` not occur in our current `divide()` function?
17. Why should we assign `result` inside an exception handler?
18. Why did we replace hardcoded input with `input()`?
19. Why is `tool_choice="auto"` suitable for our interactive calculator?
20. Explain the complete function-calling workflow in your own words.

---

## 18. Day 5 revision checklist

- [ ] Explain function calling.
- [ ] Distinguish tool definitions from Python functions.
- [ ] Explain the important fields in a tool schema.
- [ ] Explain `auto`, `required`, and `none`.
- [ ] Extract function names and arguments from tool calls.
- [ ] Explain JSON parsing using `json.loads()`.
- [ ] Explain the tool registry.
- [ ] Explain `**arguments`.
- [ ] Execute a requested Python function dynamically.
- [ ] Send results back with the matching `tool_call_id`.
- [ ] Explain why conversation history is maintained.
- [ ] Explain multiple tool calls using a `for` loop.
- [ ] Explain repeated tool-calling rounds using a `while` loop.
- [ ] Handle common Python execution errors.
- [ ] Accept dynamic user input.
- [ ] Explain the complete workflow without looking at the code.

---

## 19. Git checkpoint

Save this file as:

```text
agentic-ai/notes/05-function-calling.md
```

Then run:

```powershell
git add agentic-ai/notes/05-function-calling.md
git commit -m "Add Day 5 function calling revision notes"
git push
```

Before pushing, verify that `.env` and `.venv/` remain excluded by `.gitignore`. Never commit your API key.

---

## Key takeaway

Function calling connects an LLM with capabilities implemented by your application.

The LLM understands the user's request and decides which tool to request. Your Python application executes the requested function, sends the result back to the LLM, and the LLM produces the final response.

**The core cycle:**

```text
User request
    ↓
LLM decides
    ↓
Tool request
    ↓
Python executes
    ↓
Tool result
    ↓
LLM responds
```
