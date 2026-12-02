# Exercise 1: Create and write
with open("learning.txt", "w") as file:
    file.write("I am learning Python.\n")
    file.write("I want to become an AI Engineer.\n")
    file.write("I am learning Agentic AI.\n")


# Exercise 2: Read the file
with open("learning.txt", "r") as file:
    content = file.read()
    print(content)


# Exercise 3: Append new content
with open("learning.txt", "a") as file:
    file.write("My goal is to build real-world AI agents.\n")


# Verify appended content
with open("learning.txt", "r") as file:
    print(file.read())