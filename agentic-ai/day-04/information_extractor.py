import os
from dotenv import load_dotenv
from groq import  Groq
import json

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key :
    raise ValueError("Groq API key not found!") 
    

client =Groq(api_key=api_key)

response = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[{
        "role":"system",
        "content":"Act as an information extraction assistant."
    },
    {
        "role": "user",
        "content": """
        Extract the following information:
        - name
        - age
        - city
        - profession

        Rules:
        1. Age must be an integer.
        2. Return all four keys.
        3. If information is missing, use null.
        4. Do not invent information.
        5. Return only a valid JSON object.

        Text:Priya is a Data Analyst who lives in Bengaluru.
        """
    }
    ],
    response_format={"type":"json_object"}
)

result = response.choices[0].message.content
print(result)
data = json.loads(result)
required_fields = ["name", "age", "city", "profession"]

for field in required_fields:
    if field not in data:
        raise ValueError(f"Missing field: {field}")
    
print(data["name"])
print(data["age"])
print(data["city"])
print(data["profession"])