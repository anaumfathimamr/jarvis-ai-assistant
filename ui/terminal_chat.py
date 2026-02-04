from app.main import run_jarvis

print("🏛️ DiligentRC Assistant (type 'exit' to quit)\n")

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Assistant: Goodbye!")
        break

    response = run_jarvis(user_input)
    print(f"\nAssistant:\n{response}\n")
