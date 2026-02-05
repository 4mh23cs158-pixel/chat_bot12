import os
from azure.ai.inference import ChatCompletionsClient
from azure.ai.inference.models import SystemMessage, UserMessage, AssistantMessage
from azure.core.credentials import AzureKeyCredential
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

endpoint = "https://models.github.ai/inference"
model = "gpt-4o-mini"
token = os.getenv("GITHUB_TOKEN")

if not token:
    print("Error: GITHUB_TOKEN environment variable is not set.")
    print("Please set it in a .env file or your environment.")
    exit(1)

client = ChatCompletionsClient(
    endpoint=endpoint,
    credential=AzureKeyCredential(token),
)

messages = [
    SystemMessage("You are a helpful assistant."),
]

print("Chatbot initialized! Type 'exit' or 'quit' to stop.")

while True:
    user_input = input("You: ")
    if user_input.lower() in ["exit", "quit"]:
        break
    
    messages.append(UserMessage(user_input))
    
    response = client.complete(
        messages=messages,
        temperature=1.0,
        top_p=1.0,
        max_tokens=1000,
        model=model
    )
    
    assistant_response = response.choices[0].message.content
    print(f"Assistant: {assistant_response}")
    messages.append(AssistantMessage(assistant_response))
if __name__ == "__main__":
    main()  
