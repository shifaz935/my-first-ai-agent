
from ollama import chat
from datetime import datetime

# --------------------------------
# 1. MODEL CONFIGURATION
# --------------------------------

MODEL = "qwen2.5:3b"


# --------------------------------
# 2. CREATE TOOLS
# --------------------------------

def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b


def multiply(a: float, b: float) -> float:
    """Multiply two numbers."""
    return a * b


def subtract(a: float, b: float) -> float:
    """Subtract b from a."""
    return a - b


def divide(a: float, b: float) -> float:
    """Divide a by b."""
    if b == 0:
        return "Cannot divide by zero"
    return a / b


def get_current_datetime() -> str:
    """Get current date and time."""
    return datetime.now().strftime("%d-%m-%Y %H:%M:%S")


# --------------------------------
# 3. REGISTER TOOLS
# --------------------------------

tools = [
    add,
    multiply,
    subtract,
    divide,
    get_current_datetime
]

available_functions = {
    "add": add,
    "multiply": multiply,
    "subtract": subtract,
    "divide": divide,
    "get_current_datetime": get_current_datetime
}


# --------------------------------
# 4. CONVERSATION MEMORY
# --------------------------------

messages = [
    {
        "role": "system",
        "content": """
        You are a helpful AI assistant.

        You can use calculator tools and date tools.

        Rules:
        1. Use tools for mathematical calculations.
        2. Use the date tool for current date and time.
        3. You can use multiple tools when needed.
        4. Remember the current conversation.
        5. Give simple and clear answers.
        """
    }
]


# --------------------------------
# 5. AGENT FUNCTION
# --------------------------------

def run_agent():

    print("\nMy AI Agent is ready!")
    print("Type 'exit' to stop.")
    print("Type 'reset' to clear conversation memory.")

    while True:

        user_input = input("\nYou: ").strip()

        if user_input.lower() == "exit":
            print("Agent: Goodbye!")
            break

        # Clear short-term memory
        if user_input.lower() == "reset":

            messages[:] = messages[:1]

            print("Agent: Conversation memory cleared.")
            continue

        # Store user message
        messages.append({
            "role": "user",
            "content": user_input
        })

        # --------------------------------
        # 6. AGENT TOOL-CALLING LOOP
        # --------------------------------

        for step in range(5):

            response = chat(
                model=MODEL,
                messages=messages,
                tools=tools
            )

            # Store AI response
            messages.append(response.message)

            # If no tool is requested,
            # return the final answer.
            if not response.message.tool_calls:

                print("\nAgent:", response.message.content)
                break

            # Execute requested tools
            for tool_call in response.message.tool_calls:

                function_name = tool_call.function.name

                arguments = tool_call.function.arguments

                print(
                    f"\n[Using tool: {function_name}]"
                )

                if function_name not in available_functions:

                    result = "Tool not available."

                else:

                    try:
                        function = available_functions[function_name]

                        result = function(**arguments)

                    except Exception as error:

                        result = f"Tool error: {error}"

                print("[Tool result:", result, "]")

                # Send tool result to LLM
                messages.append({
                    "role": "tool",
                    "tool_name": function_name,
                    "content": str(result)
                })

        else:

            print(
                "Agent: Maximum tool steps reached."
            )


# --------------------------------
# 7. START THE AGENT
# --------------------------------

if __name__ == "__main__":
    run_agent()
