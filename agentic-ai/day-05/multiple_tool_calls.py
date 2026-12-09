
# ==========================================
# 1. IMPORT REQUIRED LIBRARIES AND FUNCTIONS
# ==========================================

import os
import json

from dotenv import load_dotenv
from groq import Groq

# Import calculator functions from our separate Python file
from calculator_tool import add, subtract, multiply, divide


# ==========================================
# 2. TOOL REGISTRY
# ==========================================

# Store function names as dictionary keys and
# corresponding Python functions as values.
# This allows us to execute functions dynamically.

available_functions = {
    "add": add,
    "subtract": subtract,
    "multiply": multiply,
    "divide": divide
}


# ==========================================
# 3. ENVIRONMENT AND API KEY SETUP
# ==========================================

# Load environment variables from the .env file
load_dotenv()

# Retrieve Groq API key
api_key = os.getenv("GROQ_API_KEY")

# Stop execution if API key is missing
if not api_key:
    raise ValueError("Groq API key not found!")


# ==========================================
# 4. INITIALIZE GROQ CLIENT
# ==========================================

# Create Groq client using the API key
client = Groq(api_key=api_key)


# ==========================================
# 5. DEFINE AVAILABLE TOOLS
# ==========================================

# Provide tool definitions to the LLM.
# The LLM uses these descriptions and JSON schemas
# to understand which functions it can request
# and what arguments each function requires.

tools = [
    {
        "type": "function",
        "function": {
            "name": "multiply",
            "description": "Multiply two numbers.",
            "parameters": {
                "type": "object",
                "properties": {
                    "a": {"type": "number"},
                    "b": {"type": "number"}
                },
                "required": ["a", "b"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "add",
            "description": "Add two numbers.",
            "parameters": {
                "type": "object",
                "properties": {
                    "a": {"type": "number"},
                    "b": {"type": "number"}
                },
                "required": ["a", "b"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "subtract",
            "description": "Subtract the second number from the first.",
            "parameters": {
                "type": "object",
                "properties": {
                    "a": {"type": "number"},
                    "b": {"type": "number"}
                },
                "required": ["a", "b"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "divide",
            "description": "Divide the first number by the second.",
            "parameters": {
                "type": "object",
                "properties": {
                    "a": {"type": "number"},
                    "b": {"type": "number"}
                },
                "required": ["a", "b"]
            }
        }
    }
]


# ==========================================
# 6. USER MESSAGE
# ==========================================

# Provide the user's question to the LLM

messages = [
    {
        "role": "system",
        "content": "When the user requests multiple independent calculations, call the appropriate tool for each calculation. Use all necessary tools."
    },
    {
        "role": "user",
        "content": "Calculate 20 + 10 and 50 multiplied by 5. Give me both results."
    }
]


# ==========================================
# 7. FIRST API CALL
# ==========================================

# Send the user's question and available tool definitions.
# tool_choice="required" forces the LLM to request a tool.

response = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=messages,
    tools=tools,
    tool_choice="auto"
)


# ==========================================
# 8. EXTRACT TOOL CALL
# ==========================================

# Extract the assistant's response
message = response.choices[0].message
print(message)

# ==========================================
# 9. HANDLE TOOL CALLS
# ==========================================

# Continue as long as the LLM requests tools

while message.tool_calls:

    # Add assistant's response to conversation history
    messages.append(message)

    # Process every tool requested in this response
    for tool_call in message.tool_calls:

        # Extract function name and arguments
        function_name = tool_call.function.name
        arguments = json.loads(tool_call.function.arguments)

        # Retrieve the corresponding Python function
        function_to_call = available_functions[function_name]

        # Execute the function
        result = function_to_call(**arguments)

        print(f"{function_name}: {result}")

        # Send the result back as a tool message
        messages.append({
            "role": "tool",
            "tool_call_id": tool_call.id,
            "content": str(result)
        })

    # Ask Groq for its next response
    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=messages,
        tools=tools,
        tool_choice="auto"
    )

    message = response.choices[0].message


# ==========================================
# 10. DISPLAY FINAL ANSWER
# ==========================================

print("Final Answer:", message.content)