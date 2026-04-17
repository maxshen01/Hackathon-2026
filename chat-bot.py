import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

chat = client.chats.create(model="gemini-2.5-flash-lite")

print("--- Gemini Chatbot (Type 'exit' to quit) ---")

while True:
    user_input = input("You: ")
    
    if user_input.lower() in ["exit", "quit", "q"]:
        print("Goodbye!")
        break

    response = chat.send_message(user_input)
    
    print(f"Gemini: {response.text}\n")
