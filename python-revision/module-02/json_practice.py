import json

# Exercise 1 – Convert dictionary to JSON

student = {
    "name": "Rahul",
    "age": 23,
    "skills": ["Python", "Java", "React"],
    "is_employed": False
}

json_student_data=json.dumps(student)
print(json_student_data)
print(type(json_student_data))


# Exercise 2 – Convert JSON to dictionary

json_data = '{"name": "Alex", "age": 25, "city": "Hyderabad"}'

user = json.loads(json_data)
print(user)
print(type(user))


# Exercise 3 – Save and read JSON

assistant = {
    "name": "My AI Assistant",
    "model": "GPT",
    "capabilities": ["answer questions", "search", "summarize"]
}


with open("assistant.json","w") as file:
    json.dump(assistant,file)
    
with open("assistant.json","r") as file:
    conversation = json.load(file)
    print(f"Name: {conversation['name']}")
    print(f"Capabilities: {conversation['capabilities']}")

# Exercise 4 – Mini AI conversation storage
conversation = {
    "user": "Alex",
    "messages": [
        "Hi",
        "What is Python?",
        "Explain AI agents"
    ]
}

with open("conversation.json","w") as file:
    json.dump(conversation,file)
    
with open("conversation.json","r") as file:
    conversation = json.load(file)
    
    for number , message in enumerate(conversation["messages"], start=1):
        print(f"{number}. {message}")