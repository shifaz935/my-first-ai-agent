
import datetime

# TOOL 1: Calculator
def calculator():
    print("Enter two numbers:")
    a = float(input("First number: "))
    b = float(input("Second number: "))

    print("Choose operation: +, -, *, /")
    operation = input("Operation: ")

    if operation == "+":
        print("Answer:", a + b)
    elif operation == "-":
        print("Answer:", a - b)
    elif operation == "*":
        print("Answer:", a * b)
    elif operation == "/":
        if b != 0:
            print("Answer:", a / b)
        else:
            print("Cannot divide by zero")
    else:
        print("Invalid operation")


# TOOL 2: Date and time
def show_time():
    now = datetime.datetime.now()
    print("Current date and time:", now)


# AGENT: Decide which tool to use
def ai_agent():

    print("Hello! I am your first AI Agent.")

    while True:

        print("\nWhat can I do for you?")
        print("1. Calculate")
        print("2. Show date and time")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            calculator()

        elif choice == "2":
            show_time()

        elif choice == "3":
            print("Goodbye!")
            break

        else:
            print("Please choose a valid option.")


# Start the agent
ai_agent()
