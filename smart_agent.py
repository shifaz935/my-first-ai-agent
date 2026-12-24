
import json
import os
from ollama import chat

MODEL = "qwen2.5:3b"
MEMORY_FILE = "memory.json"

# Load long-term memory
def load_memory():
    if os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, "r") as file:
            return json.load(file)
    return {}

# Save long-term memory
def save_memory(memory):
    with open(MEMORY_FILE, "w") as file:
        json.dump(memory, file, indent=4)

memory = load_memory()

# Tool 1: Calculator
def calculator(a: float, b: float, operation: str) -> str:
    if operation == "add":
        return str(a + b)
    elif operation == "subtract":
        return str(a - b)
    elif operation == "multiply":
        return str(a * b)
    elif operation == "divide":
        if b == 0:
            return "Cannot divide by zero"
        return str(a / b)
    return "Unknown operation"

# Tool 2: Remember information
def remember(key: str, value: str) -> str:
    memory[key] = value
    save_memory(memory)
    return f"I saved {key} successfully."

# Tool 3: Recall information
def recall(key: str) -> str:
    return memory.get(key, "I don't have that information.")

# Available tools
tools = [
    {
        "type": "function",
        "function": {
            "name": "calculator",
            "description": "Perform mathematical calculations",
            "parameters": {
                "type": "object",
                "properties": {
                    "a": {"type": "number"},
                    "b": {"type": "number"},
                    "operation": {
                        "type": "string",
                        "enum": ["add", "subtract", "multiply", "divide"]
                    }
                },
                "required": ["a", "b", "operation"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "remember",
            "description": "Save user information in long-term memory",
            "parameters": {
                "type": "object",
                "properties": {
                    "key": {"type": "string"},
                    "value": {"type": "string"}
                },
                "required": ["key", "value"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "recall",
            "description": "Retrieve saved user information",
            "parameters": {
                "type": "object",
                "properties": {
                    "key": {"type": "string"}
                },
                "required": ["key"]
            }
        }
    }
]

# Connect tool names to Python functions
available_functions = {
    "calculator": calculator,
    "remember": remember,
    "recall": recall
}

messages = [
    {
        "role": "system",
        "content": (
            "You are a helpful AI assistant. "
            "Use calculator for calculations. "
            "Use remember to save information when the user asks you to remember it. "
            "Use recall when the user asks about previously saved information. "
            "Do not claim you saved or recalled something unless the tool succeeds."
        )
    }
]

print("Smart AI Agent is ready!")
print("Type 'exit' to stop.")

while True:
    user_input = input("\nYou: ").strip()

    if user_input.lower() == "exit":
        print("Agent: Goodbye!")
        break

    messages.append({
        "role": "user",
        "content": user_input
    })

    try:
        for step in range(5):
            response = chat(
                model=MODEL,
                messages=messages,
                tools=tools
            )

            messages.append(response.message)

            if not response.message.tool_calls:
                print("\nAgent:", response.message.content)
                break

            for tool_call in response.message.tool_calls:
                name = tool_call.function.name
                arguments = tool_call.function.arguments

                function = available_functions.get(name)

                if function:
                    result = function(**arguments)
                else:
                    result = "Tool not found"

                messages.append({
                    "role": "tool",
                    "tool_name": name,
                    "content": str(result)
                })

        else:
            print("Agent: Maximum tool steps reached.")

    except Exception as error:
        print("Error:", error)
