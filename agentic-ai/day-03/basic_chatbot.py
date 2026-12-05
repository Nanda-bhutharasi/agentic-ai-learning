import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

system_prompt = "You are a helpful Python tutor."
user_prompt = "What is a Python function?"

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

response = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt}
    ]
)

print(response.choices[0].message.content)
