import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("Groq API key not found!")

system_prompt = "You are a helpful Python tutor. Give answers in one line only."

client = Groq(api_key=api_key)

print("AI Chatbot Started!")

while True:
    user_prompt = input("Ask your question (or 'exit' to quit): ")

    if user_prompt.lower() in ["exit", "quit"]:
        print("Chatbot stopped. Goodbye!")
        break

    if not user_prompt.strip():
        print("Please enter a question.")
        continue

    print(f"You: {user_prompt}")

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ]
    )

    print(f"AI: {response.choices[0].message.content}")
    print(response.model)
    print(response.choices[0].finish_reason)
    print("Prompt Tokens:", response.usage.prompt_tokens)
    print("Completion Tokens:", response.usage.completion_tokens)
    print("Total Tokens:", response.usage.total_tokens)