import os
import requests
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def get_weather(city: str) -> str:
    """Fetches the current weather for a specific city."""
    url = f"https://wttr.in/{city}?format=3"
    try:
        response = requests.get(url, timeout=5)
        return response.text.strip()
    except Exception as e:
        return f"Weather lookup failed: {str(e)}"

def convert_currency(amount: float, from_currency: str, to_currency: str) -> str:
    """Converts money between different currencies."""
    url = f"https://api.frankfurter.dev/v1/latest?amount={amount}&from={from_currency}&to={to_currency}"
    try:
        data = requests.get(url, timeout=5).json()
        converted = data['rates'][to_currency]
        return f"{amount} {from_currency} is worth {converted} {to_currency} today."
    except Exception as e:
        return f"Currency conversion failed: {str(e)}"

tools = [get_weather, convert_currency]

chat = client.chats.create(
    model="gemini-3-flash-preview",
    config=types.GenerateContentConfig(
        tools=tools,
        system_instruction=(
            "You are a Holiday Planning Agent. You have access to tools for weather "
            "and currency. Always check the facts before giving travel advice."
        ),
        
        thinking_config=types.ThinkingConfig(
            thinking_level="MEDIUM",
            include_thoughts=True
        )
    )
)

print("Holiday Agent...")
user_request = "I have £100 spending money. I want to go to a warm country this weekend. Where would you recommend?"
print(f"User Request: {user_request}\n")

response = chat.send_message(user_request)

while True:
    for part in response.parts:
        if part.thought:
            print(f"\033[94m[Agent's Thoughts]:\033[0m\n{part.text}\n")

    function_calls = [part.function_call for part in response.parts if part.function_call]
    
    if not function_calls:
        print(f"\033[92m[Final Advice]:\033[0m\n{response.text}")
        break

    tool_responses = []
    for call in function_calls:
        print(f"\033[93m[Action]:\033[0m Calling {call.name} with {call.args}...")
        
        if call.name == "get_weather":
            result = get_weather(**call.args)
        elif call.name == "convert_currency":
            result = convert_currency(**call.args)
            
        print(f"  └─ Result: {result}")
        
        tool_responses.append(
            types.Part.from_function_response(name=call.name, response={'result': result})
        )

    response = chat.send_message(tool_responses)
