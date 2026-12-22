
from ollama import chat
from datetime import datetime

# MODEL NAME
MODEL = "qwen2.5:3b"


# TOOL 1: Addition
def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b


# TOOL 2: Multiplication
def multiply(a: float, b: float) -> float:
    """Multiply two numbers."""
    return a * b


# TOOL 3: Subtraction
def subtract(a: float, b: float) -> float:
    """Subtract the second number from the first."""
    return a - b


# TOOL 4: Division
def divide(a: float, b: float) -> float:
    """Divide the first number by the second."""
    if b == 0:
        return "Cannot divide by zero"
    return a / b


# TOOL 5: Current date and time
def get_current_datetime() -> str:
    """Get the computer's current date and time."""
    return datetime.now().strftime("%d-%m-%Y %H:%M:%S")


# REGISTER AVAILABLE TOOLS
tools = [
    add,
    multiply,
    subtract,
    divide,
    get_current_datetime
]

# CONNECT TOOL NAMES TO PYTHON FUNCTIONS
available_functions = {
    "add": add,
    "multiply": multiply,
    "subtract": subtract,
    "divide": divide,
    "get_current_datetime": get_current_datetime
}


# AGENT INSTRUCTIONS
messages = [
    {
        "role": "system",
        "content": """
        You are a helpful AI assistant.
        You can use calculator tools and date/time tools.
        Use the correct tool whenever a calculation
        or current date/time is requested.
        Explain your final answers in simple English.
        """
    }
]


# MAIN AGENT LOOP
def run_agent():

    print("AI Agent is ready!")
    print("Type 'exit' to stop.")

    while True:

        user_input = input("\nYou: ")

        if user_input.lower() == "exit":
            print("Agent: Goodbye!")
            break

        messages.append({
            "role": "user",
            "content": user_input
        })

        # LET THE LLM DECIDE WHETHER TO USE A TOOL
        for step in range(5):

            response = chat(
                model=MODEL,
                messages=messages,
                tools=tools
            )

            messages.append(response.message)

            # CHECK WHETHER THE MODEL REQUESTED A TOOL
            if not response.message.tool_calls:
                print("\nAgent:", response.message.content)
                break

            # EXECUTE REQUESTED TOOLS
            for tool_call in response.message.tool_calls:

                function_name = tool_call.function.name
                arguments = tool_call.function.arguments

                print("\n[Agent is using tool:", function_name, "]")

                if function_name in available_functions:

                    function = available_functions[function_name]

                    result = function(**arguments)

                    print("[Tool result:", result, "]")

                else:
                    result = "Unknown tool"

                # SEND TOOL RESULT BACK TO THE LLM
                messages.append({
                    "role": "tool",
                    "tool_name": function_name,
                    "content": str(result)
                })

        else:
            print("Agent: I reached the maximum tool steps.")


# START THE AGENT
if __name__ == "__main__":
    run_agent()
