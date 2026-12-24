
import json
import os

MEMORY_FILE = "memory.json"

def load_memory():
    if os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, "r") as file:
            return json.load(file)
    return {}

def save_memory(memory):
    with open(MEMORY_FILE, "w") as file:
        json.dump(memory, file, indent=4)

memory = load_memory()

while True:
    print("\n1. Remember something")
    print("2. Recall something")
    print("3. Exit")

    choice = input("Choose: ")

    if choice == "1":
        key = input("What should I remember? ")
        value = input("What is the information? ")

        memory[key] = value
        save_memory(memory)

        print("I saved that information!")

    elif choice == "2":
        key = input("What should I recall? ")

        if key in memory:
            print("I remember:", memory[key])
        else:
            print("I don't know that information.")

    elif choice == "3":
        break
