import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("Groq API key not found!")

client = Groq(api_key=api_key)

prompt_template = """
You are an AI assistant.

Task:
{task}

Requirements:
- Follow the task instructions carefully.
- Preserve the original meaning wherever applicable.
- Avoid adding unrelated information.
- Provide a clear and accurate response.
"""


task_instructions = {
    "1": "Summarise the provided text into simple, concise points.",
    "2": "Explain concepts using beginner-friendly language and examples.",
    "3": "Correct grammatical mistakes without changing the original meaning.",
    "4": "Answer questions clearly and accurately."
}

print("===== AI TEXT ASSISTANT =====")

def print_options():
    print("1. Summarise Text")
    print("2. Explain a Concept")
    print("3. Correct Grammar")
    print("4. Ask a Question")
    print("5. Exit")
 
while True :
    
    print_options()
    
    user_selected = input("Choose an option:")
    
    if user_selected not in ["1", "2", "3", "4", "5"]:
        print("Please select a valid option.")
        continue
    
    if user_selected == "5":
        print("Chatbot stopped. Goodbye!")
        break
        
    user_prompt = input("Enter your text or question:") 
       
    if not user_prompt.strip():
        print("Please enter a question.")
        continue
    
    
    system_prompt = prompt_template.format(
    task=task_instructions[user_selected]
    )
    
    messages = [
    {
        "role": "system",
        "content": system_prompt
    },
    {
        "role": "user",
        "content": user_prompt
    }
    ]
        
    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=messages
    )
    print(f"AI: {response.choices[0].message.content}")
    
            