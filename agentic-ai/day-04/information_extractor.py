import os
from dotenv import load_dotenv
from groq import  Groq
import json

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key :
    raise ValueError("Groq API key not found!") 
    
prompt_template="""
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

        Text:{text}
        """
      

client =Groq(api_key=api_key)

text = input("Enter a sentence: ").strip()

if not text:
    print("Please enter some text.")
    exit()

user_prompt = prompt_template.format(
    text=text
)


try:
    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "system",
                "content": "Act as an information extraction assistant."
            },
            {
                "role": "user",
                "content": user_prompt
            }
        ],
        response_format={"type": "json_object"}
    )

except Exception as e:
    print(f"API request failed: {e}")
    exit()

result = response.choices[0].message.content
print(result)
try:
    data = json.loads(result)
    
    if not isinstance(data, dict):
            raise ValueError("Expected a JSON object.")

except json.JSONDecodeError:
    print("The LLM returned invalid JSON.")
    exit()

required_fields = ["name", "age", "city", "profession"]

for field in required_fields:
    if field not in data:
        raise ValueError(f"Missing field: {field}")
    
if data["age"] is not None and type(data["age"]) is not int:
        raise ValueError("Age must be an integer or None")
    
if data["age"] is not None:
        if data["age"] < 0 or data["age"] > 120:
            raise ValueError("Age must be between 0 and 120")
        
    
print(data["name"])
print(data["age"])
print(data["city"])
print(data["profession"])