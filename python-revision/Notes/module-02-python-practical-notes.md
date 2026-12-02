# Python Revision — Module 2

Practical reference notes for comprehensions, function arguments, exceptions, files, JSON, HTTP GET requests, modules, packages, and virtual environments.

## 1. List comprehensions

A list comprehension creates a list from an iterable.

```python
numbers = [1, 2, 3, 4, 5]
squares = [number ** 2 for number in numbers]
evens = [number for number in numbers if number % 2 == 0]
```

General pattern: `[expression for item in iterable if condition]`.

Use comprehensions for simple transformations and filters. A normal loop may be clearer for complex logic.

## 2. Dictionary comprehensions

A dictionary comprehension creates a dictionary from an iterable.

```python
numbers = [1, 2, 3]
squares = {number: number ** 2 for number in numbers}

ages = {"Alex": 25, "Sam": 16, "Jordan": 19}
adults = {
    name: age
    for name, age in ages.items()
    if age >= 18
}
```

General pattern: `{key_expression: value_expression for item in iterable if condition}`.

## 3. `*args` and `**kwargs`

`*args` collects extra positional arguments into a tuple.

```python
def calculate_sum(*args):
    return sum(args)

print(calculate_sum(10, 20, 30))
```

`**kwargs` collects extra keyword arguments into a dictionary.

```python
def display_profile(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

display_profile(name="Alex", role="Developer")
```

They can be combined:

```python
def create_order(customer, *items, **details):
    print(customer, items, details)

create_order("Alex", "Keyboard", "Mouse", payment="UPI")
```

The conventional parameter names are `args` and `kwargs`; the `*` and `**` provide the behaviour. Avoid using names such as `sum` or `list` for variables when you need the built-ins.

## 4. Exception handling

Use `try` and `except` to handle runtime errors.

```python
try:
    age = int(input("Enter age: "))
except ValueError:
    print("Please enter a valid number.")
```

Put operations that may fail inside `try`; for example, `int(input())` can raise `ValueError`.

Handle different expected exceptions separately:

```python
try:
    number = int(input("Enter a number: "))
    print(100 / number)
except ValueError:
    print("Enter a valid integer.")
except ZeroDivisionError:
    print("Cannot divide by zero.")
```

A `finally` block runs whether an exception occurred or not:

```python
try:
    print("Processing")
finally:
    print("Finished")
```

Prefer catching specific exceptions. Avoid silently swallowing unexpected errors.

## 5. File handling

Common file modes:

| Mode | Purpose |
|---|---|
| `r` | Read |
| `w` | Write; creates or overwrites |
| `a` | Append |
| `x` | Create; fails if the file already exists |

Write:

```python
with open("learning.txt", "w", encoding="utf-8") as file:
    file.write("I am learning Python.\\n")
    file.write("I am learning Agentic AI.\\n")
```

Read:

```python
with open("learning.txt", "r", encoding="utf-8") as file:
    content = file.read()
    print(content)
```

Append:

```python
with open("learning.txt", "a", encoding="utf-8") as file:
    file.write("My goal is to build real-world AI agents.\\n")
```

Prefer `with open(...)` because it closes the file automatically, including if an error occurs. An `"x"` file handle is for creation; open the file separately in `"r"` mode to read it.

## 6. JSON

JSON (JavaScript Object Notation) is a text format for exchanging structured data. APIs and LLM services commonly use it.

Python and JSON values look similar but differ:

| Python | JSON |
|---|---|
| `dict` | object |
| `list` | array |
| `True` | `true` |
| `False` | `false` |
| `None` | `null` |

The four important methods:

```python
import json

user = {"name": "Alex", "age": 25, "is_learning_ai": True}

json_string = json.dumps(user)       # Python object -> JSON string
python_dict = json.loads(json_string) # JSON string -> Python object

with open("user.json", "w", encoding="utf-8") as file:
    json.dump(user, file, indent=4)   # Write JSON file

with open("user.json", "r", encoding="utf-8") as file:
    loaded_user = json.load(file)     # Read JSON file
```

| Method | Purpose |
|---|---|
| `json.dumps()` | Python object to JSON string |
| `json.loads()` | JSON string to Python object |
| `json.dump()` | Write Python object as JSON to a file |
| `json.load()` | Read JSON from a file |

`indent=4` makes a JSON file easier to read.

## 7. HTTP requests and APIs

An API is an interface that lets software applications communicate. In a common web API interaction, a client sends a request, a server processes it, and the server returns a response.

Common HTTP methods:

| Method | Typical purpose |
|---|---|
| GET | Retrieve information |
| POST | Submit data or request creation |
| PUT/PATCH | Replace or update data |
| DELETE | Delete a resource |

This revision covered GET requests. POST requests were intentionally skipped.

Install the `requests` library in the active environment:

```powershell
uv pip install requests
```

Send a GET request:

```python
import requests

url = "https://jsonplaceholder.typicode.com/users/1"
response = requests.get(url)

print(response.status_code)
print(response.text)
```

### Response text and JSON

```python
user = response.json()
print(type(user))  # Usually dict for this endpoint
print(user["name"])
print(user["address"]["city"])
```

- `response.text` returns the response body as text.
- `response.json()` parses a JSON response into Python data, often a dictionary or list.

Nested JSON can be accessed like nested dictionaries:

```python
city = user["address"]["city"]
latitude = user["address"]["geo"]["lat"]
company = user["company"]["name"]
```

### Important status codes

| Code | Meaning |
|---|---|
| 200 | OK — request succeeded |
| 201 | Created |
| 400 | Bad Request |
| 401 | Unauthorized — authentication missing or invalid |
| 403 | Forbidden — access not allowed |
| 404 | Not Found |
| 500 | Internal Server Error |

A 404 means the requested resource was not found. It does not mean the HTTP communication itself failed.

Check a status code:

```python
if response.status_code == 200:
    print("Request successful")
else:
    print("Request failed")
```

`print(response)` displays a short summary such as `<Response [200]>`; use `.text` or `.json()` to inspect the response body.

### `raise_for_status()` and errors

```python
import requests

url = "https://jsonplaceholder.typicode.com/users/999"

try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    user = response.json()
    print(user)
except requests.exceptions.HTTPError:
    print("Something went wrong while fetching user data.")
except requests.exceptions.RequestException as error:
    print("A request-related error occurred:", error)
```

- `raise_for_status()` raises `HTTPError` for unsuccessful 4xx or 5xx responses.
- `RequestException` is a broader base class for request-related errors, including connection and timeout errors.
- A timeout helps prevent a request from waiting indefinitely.

JSONPlaceholder is a testing API; its sample data is not a real user database.

## 8. Modules and packages

A **module** is a Python file containing reusable code.

Example structure:

```text
project/
├── main.py
└── calculator.py
```

`calculator.py`:

```python
def add(a, b):
    return a + b
```

`main.py`:

```python
import calculator
print(calculator.add(10, 20))
```

Common import styles:

```python
import calculator
calculator.add(10, 20)

from calculator import add
add(10, 20)

import calculator as calc
calc.add(10, 20)
```

A **package** organises related modules into directories:

```text
ai_assistant/
├── main.py
└── tools/
    ├── __init__.py
    ├── calculator.py
    └── search.py
```

Import from a package:

```python
from tools.calculator import add
```

An `__init__.py` file is commonly used to mark a regular package and may be empty. Python also supports namespace packages.

## 9. Virtual environments and dependencies

A virtual environment isolates a project's installed packages from other projects and helps avoid dependency conflicts.

The project environment was created with:

```powershell
uv venv --python 3.13 .venv
```

Activate it in Windows PowerShell:

```powershell
.\\.venv\\Scripts\\Activate.ps1
```

An active environment is usually shown as `(.venv)` at the start of the terminal prompt.

Install a dependency:

```powershell
uv pip install requests
```

Useful commands:

| Command | Purpose |
|---|---|
| `uv venv` | Create a virtual environment |
| `uv pip install requests` | Install a package |
| `uv pip list` | List installed packages |
| `uv pip freeze` | Display installed package versions |
| `uv pip freeze > requirements.txt` | Save dependency versions |
| `uv pip install -r requirements.txt` | Install from requirements file |

`requirements.txt` is a simple way to record dependencies. Modern `uv` projects can also use `pyproject.toml` and `uv.lock`.

### Git safety

Do not commit the virtual environment or secret files. Keep entries like these in `.gitignore`:

```gitignore
.venv/
venv/
__pycache__/
*.pyc
.env
.env.*
.ipynb_checkpoints/
```

Never commit API keys, passwords, or tokens.

## 10. Intentionally skipped

To keep the revision focused on practical Agentic AI prerequisites:

- Lambda functions — skipped.
- POST requests — skipped.
- Deep coverage of advanced package organisation and dependency tooling — deferred.

## 11. Quick reference

| Topic | Remember |
|---|---|
| List comprehension | `[expression for item in iterable]` |
| Dictionary comprehension | `{key: value for item in iterable}` |
| `*args` | Extra positional arguments as a tuple |
| `**kwargs` | Extra keyword arguments as a dictionary |
| `try/except` | Handle runtime exceptions |
| `with open()` | Opens a file and closes it automatically |
| `json.dumps()` | Python object to JSON string |
| `json.loads()` | JSON string to Python object |
| `json.dump()` | Write JSON to a file |
| `json.load()` | Read JSON from a file |
| `requests.get()` | Send an HTTP GET request |
| `response.json()` | Parse a JSON response |
| `raise_for_status()` | Raise HTTP errors for 4xx/5xx responses |
| Module | A reusable Python file |
| Package | Organises related modules |
| Virtual environment | Isolates project dependencies |

## 12. How this connects to Agentic AI

- Lists and dictionaries represent messages, tools, and structured data.
- Functions implement reusable agent operations and tools.
- Comprehensions transform and filter data.
- Exception handling helps manage failed tool and API calls.
- File handling and JSON store and exchange structured information.
- HTTP requests communicate with external services.
- Modules and packages organise an agent project.
- Virtual environments manage dependencies safely.

This is a practical foundation, not an exhaustive Python reference. Learn additional Python features as your AI projects require them.
