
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
        "role": "user",
        "content": "Divide 500 by 25"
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
    tool_choice="required"
)


# ==========================================
# 8. EXTRACT TOOL CALL
# ==========================================

# Extract the assistant's response
message = response.choices[0].message
print(message)

# Check whether the LLM requested a tool
if message.tool_calls:

    # Retrieve the first requested tool
    tool_call = message.tool_calls[0]

    # Extract function name and arguments
    function_name = tool_call.function.name

    # Convert JSON arguments into a Python dictionary
    arguments = json.loads(tool_call.function.arguments)


    # ==========================================
    # 9. EXECUTE THE SELECTED PYTHON FUNCTION
    # ==========================================

    # Retrieve the corresponding function from the tool registry
    function_to_call = available_functions[function_name]

    # Execute the selected function with the provided arguments
    result = function_to_call(**arguments)


    # ==========================================
    # 10. RETURN TOOL RESULT TO THE LLM
    # ==========================================

    # Add the assistant's tool request to conversation history
    messages.append(message)

    # Add Python's execution result as a tool message
    messages.append({
        "role": "tool",
        "tool_call_id": tool_call.id,
        "content": str(result)
    })


    # ==========================================
    # 11. SECOND API CALL
    # ==========================================

    # Send the updated conversation history to the LLM.
    # The LLM now has access to the Python function's result.

    final_response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=messages,
        tools=tools
    )


    # ==========================================
    # 12. DISPLAY FINAL RESPONSE
    # ==========================================

    # Print the LLM's final natural-language answer
    print("Final Answer:", final_response.choices[0].message.content)
