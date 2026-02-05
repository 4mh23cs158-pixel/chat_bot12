from ai import get_ai_response
print("Chatbot initialized! Type 'exit' or 'quit' to stop.")
print("------------------------------------------------")

while True:
    user_input = input("You: ")
    if user_input.lower() in ["exit", "quit"]:
        break
    response = get_ai_response(user_input)
    print(f"AI: {response}")