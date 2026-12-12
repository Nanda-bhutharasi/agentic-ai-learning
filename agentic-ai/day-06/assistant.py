import os
import json
from dotenv import load_dotenv
from groq import Groq

from tools.text_tools import count_characters, count_words
from tools.datetime_tool import get_current_datetime
from tools.calculator import add, subtract, multiply, divide

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY is missing. Check your .env file.")

client = Groq(api_key=api_key)


available_functions = {
    "add": add,
    "subtract": subtract,
    "multiply": multiply,
    "divide": divide,
    "get_current_datetime": get_current_datetime,
    "count_words": count_words,
    "count_characters": count_characters,
}

tools = [
    {
        "type": "function",
        "function": {
            "name": "add",
            "description": "Add two numbers.",
            "parameters": {
                "type": "object",
                "properties": {
                    "a": {"type": "number", "description": "The first number."},
                    "b": {"type": "number", "description": "The second number."},
                },
                "required": ["a", "b"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "subtract",
            "description": "Subtract the second number from the first.",
            "parameters": {
                "type": "object",
                "properties": {
                    "a": {"type": "number", "description": "The number to subtract from."},
                    "b": {"type": "number", "description": "The number to subtract."},
                },
                "required": ["a", "b"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "multiply",
            "description": "Multiply two numbers.",
            "parameters": {
                "type": "object",
                "properties": {
                    "a": {"type": "number", "description": "The first number."},
                    "b": {"type": "number", "description": "The second number."},
                },
                "required": ["a", "b"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "divide",
            "description": "Divide the first number by the second.",
            "parameters": {
                "type": "object",
                "properties": {
                    "a": {"type": "number", "description": "The dividend (number to be divided)."},
                    "b": {"type": "number", "description": "The divisor (must not be zero)."},
                },
                "required": ["a", "b"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_current_datetime",
            "description": "Get the current date and time.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": [],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "count_words",
            "description": "Count the number of words in a piece of text.",
            "parameters": {
                "type": "object",
                "properties": {
                    "text": {"type": "string", "description": "The text to analyse."},
                },
                "required": ["text"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "count_characters",
            "description": "Count the number of characters in a piece of text.",
            "parameters": {
                "type": "object",
                "properties": {
                    "text": {"type": "string", "description": "The text to analyse."},
                },
                "required": ["text"],
            },
        },
    },
]

messages = [
    {
        "role": "system",
        "content": """
        You are a helpful personal AI assistant.

        Follow these instructions:
        1. Give clear and simple answers.
        2. Keep responses concise unless more detail is requested.
        3. Use available tools whenever appropriate.
        4. Never invent tool execution results.
        5. Maintain context throughout the conversation.
        """
    }
]

def execute_tool(function_name, arguments):
    try:
        function_to_call = available_functions[function_name]
        return function_to_call(**arguments)

    except KeyError:
        return "Error: Function not found!"

    except TypeError:
        return "Error: Invalid function arguments!"

    except Exception:
        return "Error: Something unexpected happened!"

while True:

    user_input = input("You: ").strip()

    if user_input.lower().rstrip(".!") == "exit":
        print("Assistant: Goodbye!")
        break

    if not user_input:
        print("Please enter a question.")
        continue

    messages.append({
        "role": "user",
        "content": user_input
    })
    
    response = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=messages,
    tools=tools,
    tool_choice="auto"
    )
    
    message = response.choices[0].message
    
    while message.tool_calls:
    
        messages.append(message)

        for tool in message.tool_calls:

            try:
                function_name = tool.function.name
                arguments = json.loads(tool.function.arguments)

                result = execute_tool(function_name, arguments)
                
            
            except json.JSONDecodeError:
                result = "Error: Invalid JSON arguments!"
            

            messages.append({
                "role": "tool",
                "tool_call_id": tool.id,
                "content": str(result)
            })
            
        response = client.chat.completions.create(
                model="openai/gpt-oss-120b",
                messages=messages,
                tools=tools,
                tool_choice="auto"
        )
        
        message = response.choices[0].message

    print(message.content)

