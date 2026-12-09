# ==========================================
# 1. IMPORT CALCULATOR FUNCTIONS
# ==========================================

from calculator_tool import add, subtract, multiply, divide


# ==========================================
# 2. TOOL REGISTRY
# ==========================================

available_functions = {
    "add": add,
    "subtract": subtract,
    "multiply": multiply,
    "divide": divide
}


# ==========================================
# 3. TOOL EXECUTION WITH ERROR HANDLING
# ==========================================

def execute_tool(function_name, arguments):

    try:
        # Retrieve the requested function
        function_to_call = available_functions[function_name]

        # Execute the function with supplied arguments
        result = function_to_call(**arguments)

        return result

    except KeyError:
        return "Error: Function not found!"

    except TypeError:
        return "Error: Invalid function arguments!"

    except ZeroDivisionError:
        return "Error: Cannot divide by zero!"


# ==========================================
# 4. TEST CASES
# ==========================================

# Test 1: Invalid function name
print("Test 1:", execute_tool("power", {"a": 2, "b": 3}))

# Test 2: Invalid arguments
print("Test 2:", execute_tool("multiply", {"a": 25}))

# Test 3: Division by zero
print("Test 3:", execute_tool("divide", {"a": 100, "b": 0}))