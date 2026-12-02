# Exercise 1

numbers = [2, 4, 6, 8, 10]

# Create a new list containing the squares of all numbers using list comprehension.

squares = [number **2 for number in numbers]
print(squares)


# Exercise 2

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Create a new list containing only numbers greater than 5.

new_list = [number for number in numbers if number > 5]
print(new_list)


# Exercise 3 – AI-related
messages = [
    "Hello",
    "",
    "Explain Python",
    "",
    "What is machine learning?",
    " ",
    "Explain AI agents"
]

# Create a new list that removes empty strings and strings containing only whitespace.

updated_messages = [ message for message in messages if message.strip()]

print(updated_messages)