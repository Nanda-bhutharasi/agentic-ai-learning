# Python Revision — Module 1

Reference notes for Lists, Dictionaries, Functions, and the mini conversation-helper exercise.

## 1. Lists

A list is an ordered, mutable collection.

```python
skills = ["Python", "Java", "React"]
print(skills[0])   # Python
print(skills[-1])  # React

skills[1] = "Spring Boot"
skills.append("LangGraph")
skills.insert(1, "JavaScript")
skills.remove("Python")
last_item = skills.pop()
del skills[0]
```

Useful operations:

```python
numbers = [5, 2, 8, 1]
print(len(numbers))
numbers.sort()
numbers.reverse()
```

### Slicing

Syntax: `items[start:stop:step]`. The stop index is excluded.

```python
items = ["a", "b", "c", "d", "e"]
print(items[1:4])   # ['b', 'c', 'd']
print(items[:3])    # First three
print(items[2:])    # From index 2
print(items[::2])   # Every second item
print(items[::-1])  # Reversed copy
```

## 2. Dictionaries

A dictionary stores key-value pairs and is useful for representing structured information.

```python
user = {"name": "Alex", "age": 25, "city": "Hyderabad"}
print(user["name"])
print(user.get("email"))  # None if key is missing
```

Add and update:

```python
user["email"] = "alex@example.com"
user["age"] = 26
user.update({"city": "Chennai", "active": True})
```

Remove:

```python
user.pop("city")
user.popitem()
del user["age"]
```

Useful views and iteration:

```python
user.keys()
user.values()
user.items()

for key, value in user.items():
    print(key, value)
```

Nested dictionaries:

```python
student = {
    "name": "Alex",
    "marks": {"maths": 85, "science": 90}
}
print(student["marks"]["maths"])
```

Use `[]` when a key must exist; use `.get()` when it might be absent.

## 3. Functions

A function is a reusable block of code.

```python
def greet(name):
    return f"Hello, {name}!"

message = greet("Alex")
print(message)
```

- `def` defines a function.
- A parameter is named in the function definition.
- An argument is supplied when calling the function.
- `return` sends a value back to the caller.
- `print()` displays a value; it does not return that value to the caller.

Multiple parameters:

```python
def add(a, b):
    return a + b
```

Default and keyword arguments:

```python
def greet(name, message="Welcome"):
    return f"{message}, {name}!"

print(greet("Alex"))
print(greet("Alex", message="Good morning"))
```

Functions can call other functions to break work into reusable steps:

```python
def calculate_total(price, quantity):
    return price * quantity

def display_total(price, quantity):
    total = calculate_total(price, quantity)
    print(f"Total: {total}")
```

## 4. Mini project — Conversation helper

This combines lists, dictionaries, and functions.

```python
user = {"name": "Alex", "messages": []}

def add_message(user, message):
    user["messages"].append(message)

def get_message_count(user):
    return len(user["messages"])

def get_latest_message(user):
    if not user["messages"]:
        return None
    return user["messages"][-1]

def display_user(user):
    print(f"User: {user['name']}")
    for message in user["messages"]:
        print("-", message)
    print(f"Message count: {get_message_count(user)}")

add_message(user, "Hi")
add_message(user, "What is Python?")
display_user(user)
print("Latest:", get_latest_message(user))
```

### Mutable objects

Lists and dictionaries are mutable. Passing a dictionary to a function lets that function modify the same object. The change remains visible outside the function.

The empty-list check in `get_latest_message()` prevents an `IndexError`.

## 5. Key takeaways

- Lists hold ordered collections.
- Dictionaries hold key-value data.
- Functions package logic for reuse.
- Nested dictionaries represent structured information.
- Know the difference between `print()` and `return`.
- Lists and dictionaries can be modified inside functions.

These fundamentals are useful for API responses, JSON data, conversation histories, and AI-agent tools.
